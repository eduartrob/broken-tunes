// login.ts — Componente de autenticación conectado al backend
import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule, Router } from '@angular/router';
import { ApiService } from '../../../services/api.service';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './login.html',
  styleUrls: ['./login.scss']
})
export class LoginComponent {
  isLoginMode = true;

  // Datos del formulario
  name = '';
  email = '';
  password = '';

  // Estado de UI
  loading = false;
  errorMsg = '';

  constructor(private api: ApiService, private router: Router) {}

  toggleMode() {
    this.isLoginMode = !this.isLoginMode;
    this.errorMsg = '';
  }

  onSubmit() {
    this.loading = true;
    this.errorMsg = '';

    if (this.isLoginMode) {
      // LOGIN
      this.api.login(this.email, this.password).subscribe({
        next: (res) => {
          localStorage.setItem('token', res.token);
          localStorage.setItem('user', JSON.stringify(res.user ?? {}));
          this.router.navigate(['/app']);
        },
        error: (err) => {
          this.loading = false;
          this.errorMsg = err.error?.error || 'Credenciales incorrectas.';
        }
      });
    } else {
      // REGISTRO
      this.api.register(this.name, this.email, this.password).subscribe({
        next: () => {
          // Tras registrarse, hacer login automático
          this.api.login(this.email, this.password).subscribe({
            next: (res) => {
              localStorage.setItem('token', res.token);
              localStorage.setItem('user', JSON.stringify(res.user ?? {}));
              this.router.navigate(['/app']);
            },
            error: () => { this.loading = false; this.isLoginMode = true; }
          });
        },
        error: (err) => {
          this.loading = false;
          this.errorMsg = err.error?.error || 'Error al registrarse.';
        }
      });
    }
  }
}