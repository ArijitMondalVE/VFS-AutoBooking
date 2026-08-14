import { Injectable, signal } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { catchError, tap } from 'rxjs/operators';
import { throwError } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  private apiUrl = '/api/auth';
  private tokenKey = 'vfs_token';
  
  // Reactive state
  currentUser = signal<any>(null);

  constructor(private http: HttpClient, private router: Router) {
    this.checkToken();
  }

  checkToken() {
    const token = localStorage.getItem(this.tokenKey);
    if (token) {
      this.fetchMe();
    }
  }

  getToken(): string | null {
    return localStorage.getItem(this.tokenKey);
  }

  isLoggedIn(): boolean {
    return !!this.getToken();
  }

  login(credentials: any) {
    const formData = new URLSearchParams();
    formData.set('username', credentials.username);
    formData.set('password', credentials.password);

    return this.http.post<any>(`${this.apiUrl}/login`, formData, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    }).pipe(
      tap(res => {
        localStorage.setItem(this.tokenKey, res.access_token);
        this.fetchMe();
        this.router.navigate(['/dashboard']);
      })
    );
  }

  logout() {
    return this.http.post(`${this.apiUrl}/logout`, {}).pipe(
      tap(() => {
        localStorage.removeItem(this.tokenKey);
        this.currentUser.set(null);
        this.router.navigate(['/login']);
      }),
      catchError(() => {
        localStorage.removeItem(this.tokenKey);
        this.currentUser.set(null);
        this.router.navigate(['/login']);
        return [];
      })
    );
  }

  private fetchMe() {
    this.http.get('/api/users/me').subscribe({
      next: (user) => this.currentUser.set(user),
      error: () => this.logout() // Invalid token
    });
  }
}
