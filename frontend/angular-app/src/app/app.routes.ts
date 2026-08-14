import { Routes } from '@angular/router';
import { inject } from '@angular/core';
import { AuthService } from './services/auth.service';
import { Router } from '@angular/router';

const authGuard = () => {
  const auth = inject(AuthService);
  const router = inject(Router);
  if (auth.isLoggedIn()) return true;
  return router.parseUrl('/login');
};

export const routes: Routes = [
  {
    path: 'login',
    loadComponent: () => import('./components/login/login.component').then(c => c.LoginComponent)
  },
  {
    path: '',
    loadComponent: () => import('./components/layout/layout.component').then(c => c.LayoutComponent),
    canActivate: [authGuard],
    children: [
      { path: '', redirectTo: 'dashboard', pathMatch: 'full' },
      { path: 'dashboard', loadComponent: () => import('./components/dashboard/dashboard.component').then(c => c.DashboardComponent) },
      { path: 'applicants', loadComponent: () => import('./components/applicants/applicants.component').then(c => c.ApplicantsComponent) },
      { path: 'booking-jobs', loadComponent: () => import('./components/booking-jobs/booking-jobs.component').then(c => c.BookingJobsComponent) },
      { path: 'interventions', loadComponent: () => import('./components/interventions/interventions.component').then(c => c.InterventionsComponent) },
    ]
  },
  { path: '**', redirectTo: 'dashboard' }
];
