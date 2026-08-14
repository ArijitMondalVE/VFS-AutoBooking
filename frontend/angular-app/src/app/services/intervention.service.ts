import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class InterventionService {
  private apiUrl = '/api/interventions';

  constructor(private http: HttpClient) {}

  getPendingInterventions(): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}?status=PENDING`);
  }

  solveIntervention(id: string, payload: any): Observable<any> {
    return this.http.post(`${this.apiUrl}/${id}/solve`, payload);
  }
}
