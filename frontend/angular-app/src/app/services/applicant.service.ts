import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ApplicantService {
  private apiUrl = '/api/applicants';

  constructor(private http: HttpClient) {}

  getApplicants(): Observable<any[]> {
    return this.http.get<any[]>(this.apiUrl);
  }

  createApplicant(applicant: any): Observable<any> {
    return this.http.post(this.apiUrl, applicant);
  }
}
