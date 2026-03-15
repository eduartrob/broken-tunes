import { Routes } from '@angular/router';
import { LandingComponent } from './features/landing/landing';
import { LoginComponent } from './features/auth/login/login';
import { LayoutComponent } from './features/player/layout/layout';

export const routes: Routes = [
  { path: '', component: LandingComponent }, 
  { path: 'login', component: LoginComponent }, 
  { path: 'app', component: LayoutComponent }, 
  { path: '**', redirectTo: '' } 
];