import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { IconComponent } from '../icon/icon.component';
import { FormsModule } from '@angular/forms';
import { AuthService } from '../../services/auth.service';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [CommonModule, IconComponent, FormsModule],
  templateUrl: './login.component.html',
  styleUrl: './login.component.css'
})
export class LoginComponent {
  credentials = { username: '', password: '' };
  isLoading = false;

  constructor(private auth: AuthService) {}

  onSubmit() {
    this.isLoading = true;
    this.auth.login(this.credentials).subscribe({
      next: () => this.isLoading = false,
      error: () => this.isLoading = false
    });
  }
}
