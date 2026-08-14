import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { ApplicantService } from '../../services/applicant.service';

@Component({
  selector: 'app-applicants',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './applicants.component.html',
  styleUrl: './applicants.component.css'
})
export class ApplicantsComponent implements OnInit {
  
  applicants: any[] = [];
  
  showModal = false;
  isSubmitting = false;
  showNationalityDropdown = false;
  newApplicant: any = {
    first_name: '',
    last_name: '',
    email: '',
    passport_number: '',
    nationality: ''
  };

  constructor(private applicantService: ApplicantService) {}

  ngOnInit() {
    this.loadApplicants();
  }

  loadApplicants() {
    this.applicantService.getApplicants().subscribe(res => {
      this.applicants = res;
    });
  }

  openModal() {
    this.showModal = true;
    this.resetForm();
  }

  closeModal() {
    this.showModal = false;
    this.showNationalityDropdown = false;
  }

  toggleNationalityDropdown() {
    this.showNationalityDropdown = !this.showNationalityDropdown;
  }

  selectNationality(nationality: string) {
    this.newApplicant.nationality = nationality;
    this.showNationalityDropdown = false;
  }

  resetForm() {
    this.newApplicant = {
      first_name: '',
      last_name: '',
      email: '',
      passport_number: '',
      nationality: ''
    };
  }

  submitApplicant() {
    this.isSubmitting = true;
    
    // Clean up empty strings to nulls for optional fields if needed
    const payload = { ...this.newApplicant };
    if (!payload.email) delete payload.email;
    if (!payload.passport_number) delete payload.passport_number;
    if (!payload.nationality) delete payload.nationality;

    this.applicantService.createApplicant(payload).subscribe({
      next: (res) => {
        this.applicants.push(res);
        this.isSubmitting = false;
        this.closeModal();
      },
      error: (err) => {
        console.error('Error creating applicant', err);
        alert('Failed to add applicant. Please check the form.');
        this.isSubmitting = false;
      }
    });
  }
}
