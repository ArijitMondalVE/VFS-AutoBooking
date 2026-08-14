import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class BookingJobService {
  private apiUrl = '/api/booking-jobs';

  constructor(private http: HttpClient) {}

  getJobs() {
    return this.http.get<any[]>(this.apiUrl);
  }

  startJob(id: string) {
    return this.http.post(`${this.apiUrl}/${id}/start`, {});
  }

  pauseJob(id: string) {
    return this.http.post(`${this.apiUrl}/${id}/pause`, {});
  }
  
  resumeJob(id: string) {
    return this.http.post(`${this.apiUrl}/${id}/resume`, {});
  }

  stopJob(id: string) {
    return this.http.post(`${this.apiUrl}/${id}/stop`, {});
  }
}
