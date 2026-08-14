import { Component, OnInit, OnDestroy } from '@angular/core';
import { CommonModule } from '@angular/common';
import { IconComponent } from '../icon/icon.component';
import { FormsModule } from '@angular/forms';
import { InterventionService } from '../../services/intervention.service';
import { WebSocketService, WsMessage } from '../../services/websocket.service';
import { Subscription } from 'rxjs';

@Component({
  selector: 'app-interventions',
  standalone: true,
  imports: [CommonModule, IconComponent, FormsModule],
  templateUrl: './interventions.component.html',
  styleUrl: './interventions.component.css'
})
export class InterventionsComponent implements OnInit, OnDestroy {
  interventions: any[] = [];
  solutions: { [id: string]: string } = {};
  private wsSub!: Subscription;
  
  constructor(
    private interventionService: InterventionService,
    private wsService: WebSocketService
  ) {}

  ngOnInit() {
    this.loadInterventions();
    this.wsService.connect();
    this.wsSub = this.wsService.getMessages().subscribe((msg: WsMessage) => {
      if (msg.event === 'intervention_created') {
        // Simple strategy: just reload the whole list to get full data
        this.loadInterventions();
      }
    });
  }

  ngOnDestroy() {
    if (this.wsSub) this.wsSub.unsubscribe();
  }
  
  loadInterventions() {
    this.interventionService.getPendingInterventions().subscribe(res => {
      this.interventions = res;
    });
  }
  
  solve(intervention: any) {
    const val = this.solutions[intervention.id];
    if (!val) return;
    const payload = intervention.type === 'OTP' ? { otp: val } : { text: val };
    
    this.interventionService.solveIntervention(intervention.id, payload).subscribe(() => {
      this.loadInterventions();
      delete this.solutions[intervention.id];
    });
  }
}
