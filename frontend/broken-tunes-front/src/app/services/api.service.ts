// src/app/services/api.service.ts
// Servicio centralizado para comunicación con el backend Flask
import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable, throwError } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { environment } from '../../environments/environment';

// --- Interfaces del Dominio ---
export interface Song {
  id: number;
  title: string;
  artist: string;
  ftpPath?: string;
  isFavorite?: boolean;
}

export interface Playlist {
  id: number;
  name: string;
  isDefault: boolean;
  userId?: number;
  icon?: string;
}

export interface User {
  id: number;
  name: string;
  email: string;
}

export interface AuthResponse {
  token: string;
  user: User;
}

@Injectable({ providedIn: 'root' })
export class ApiService {
  private baseUrl = environment.apiUrl;

  constructor(private http: HttpClient) {}

  // --- HELPERS ---
  private authHeaders(): HttpHeaders {
    const token = localStorage.getItem('token');
    return new HttpHeaders({ Authorization: `Bearer ${token}` });
  }

  private handle(req: Observable<any>): Observable<any> {
    return req.pipe(catchError(err => throwError(() => err)));
  }

  // --- AUTH ---
  login(email: string, password: string): Observable<AuthResponse> {
    return this.handle(
      this.http.post<AuthResponse>(`${this.baseUrl}/auth/login`, { email, password })
    );
  }

  register(name: string, email: string, password: string): Observable<any> {
    return this.handle(
      this.http.post(`${this.baseUrl}/auth/register`, { name, email, password })
    );
  }

  getProfile(): Observable<{ user: User }> {
    return this.handle(
      this.http.get<{ user: User }>(`${this.baseUrl}/auth/me`, {
        headers: this.authHeaders()
      })
    );
  }

  // --- SONGS ---
  getSongs(): Observable<Song[]> {
    return this.handle(this.http.get<Song[]>(`${this.baseUrl}/songs/`));
  }

  uploadSong(formData: FormData): Observable<Song> {
    return this.handle(
      this.http.post<Song>(`${this.baseUrl}/songs/`, formData, {
        headers: this.authHeaders()
      })
    );
  }

  deleteSong(id: number): Observable<any> {
    return this.handle(
      this.http.delete(`${this.baseUrl}/songs/${id}`, {
        headers: this.authHeaders()
      })
    );
  }

  getPlayUrl(id: number): string {
    return `${this.baseUrl}/songs/${id}/play`;
  }

  // --- LISTAS / PLAYLISTS ---
  getLists(): Observable<Playlist[]> {
    return this.handle(
      this.http.get<Playlist[]>(`${this.baseUrl}/lists/`, {
        headers: this.authHeaders()
      })
    );
  }

  createList(name: string): Observable<Playlist> {
    return this.handle(
      this.http.post<Playlist>(`${this.baseUrl}/lists/`, { name }, {
        headers: this.authHeaders()
      })
    );
  }

  deleteList(id: number): Observable<any> {
    return this.handle(
      this.http.delete(`${this.baseUrl}/lists/${id}`, {
        headers: this.authHeaders()
      })
    );
  }

  addSongToList(listId: number, songId: number): Observable<any> {
    return this.handle(
      this.http.post(`${this.baseUrl}/lists/${listId}/songs`, { songId }, {
        headers: this.authHeaders()
      })
    );
  }
}
