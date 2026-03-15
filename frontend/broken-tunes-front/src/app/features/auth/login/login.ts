import { Component } from '@angular/core';
import { CommonModule } from '@angular/common'; // Necesario para *ngIf
import { RouterModule } from '@angular/router'; // Para el enlace de volver al inicio

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [CommonModule, RouterModule],
  templateUrl: './login.html',
  styleUrls: ['./login.scss']
})
export class LoginComponent {
  // Variable para controlar si mostramos Login o Registro
  isLoginMode = true;

  toggleMode() {
    this.isLoginMode = !this.isLoginMode;
  }
}