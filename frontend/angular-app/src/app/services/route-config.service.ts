import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class RouteConfigService {
  private apiUrl = '/api';

  constructor(private http: HttpClient) {}

  getCountries(): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}/countries`);
  }

  getRoutes(): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}/routes`);
  }
  
  getLocations(routeId?: string): Observable<any[]> {
    const url = routeId ? `${this.apiUrl}/vfs-locations?route_id=${routeId}` : `${this.apiUrl}/vfs-locations`;
    return this.http.get<any[]>(url);
  }
}
