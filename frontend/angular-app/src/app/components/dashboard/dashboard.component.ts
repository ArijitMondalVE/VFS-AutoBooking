import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { IconComponent } from '../icon/icon.component';
import { BookingJobService } from '../../services/booking-job.service';
import { InterventionService } from '../../services/intervention.service';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, IconComponent],
  templateUrl: './dashboard.component.html',
  styleUrl: './dashboard.component.css'
})
export class DashboardComponent implements OnInit {
  activeJobs = 0;
  pendingInterventions = 0;

  constructor(
    private jobService: BookingJobService,
    private interventionService: InterventionService
  ) {}

  ngOnInit() {
    this.jobService.getJobs().subscribe(jobs => {
      this.activeJobs = jobs.filter(j => j.status === 'IN_PROGRESS').length;
    });
    
    this.interventionService.getPendingInterventions().subscribe(interventions => {
      this.pendingInterventions = interventions.length;
    });
  }
}
