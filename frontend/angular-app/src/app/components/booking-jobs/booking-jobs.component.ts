import { Component, OnInit, OnDestroy } from '@angular/core';
import { CommonModule } from '@angular/common';
import { IconComponent } from '../icon/icon.component';
import { BookingJobService } from '../../services/booking-job.service';
import { WebSocketService, WsMessage } from '../../services/websocket.service';
import { Subscription } from 'rxjs';

@Component({
  selector: 'app-booking-jobs',
  standalone: true,
  imports: [CommonModule, IconComponent],
  templateUrl: './booking-jobs.component.html',
  styleUrl: './booking-jobs.component.css'
})
export class BookingJobsComponent implements OnInit, OnDestroy {
  jobs: any[] = [];
  private wsSub!: Subscription;
  
  constructor(
    private jobService: BookingJobService,
    private wsService: WebSocketService
  ) {}

  ngOnInit() {
    this.loadJobs();
    this.wsService.connect();
    this.wsSub = this.wsService.getMessages().subscribe((msg: WsMessage) => {
      if (msg.event === 'job_updated') {
        const idx = this.jobs.findIndex(j => j.id === msg.data.id);
        if (idx !== -1) {
          this.jobs[idx].status = msg.data.status;
          this.jobs[idx].automation_state = msg.data.automation_state;
        } else {
          this.loadJobs();
        }
      }
    });
  }

  ngOnDestroy() {
    if (this.wsSub) this.wsSub.unsubscribe();
  }
  
  loadJobs() {
    this.jobService.getJobs().subscribe(res => {
      this.jobs = res;
    });
  }
  
  startJob(id: string) {
    this.jobService.startJob(id).subscribe(() => this.loadJobs());
  }
  
  pauseJob(id: string) {
    this.jobService.pauseJob(id).subscribe(() => this.loadJobs());
  }
  
  stopJob(id: string) {
    this.jobService.stopJob(id).subscribe(() => this.loadJobs());
  }
  
  getStatusBadgeClass(status: string) {
    if (status === 'IN_PROGRESS') return 'badge-info';
    if (status === 'BOOKING_SUCCESSFUL') return 'badge-success';
    if (status === 'MANUAL_ACTION_REQUIRED') return 'badge-warning';
    if (status === 'FAILED' || status === 'STOPPED') return 'badge-danger';
    return 'badge-info';
  }
}
