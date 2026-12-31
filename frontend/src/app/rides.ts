// The only file that talks to the Python API.
import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';

const API_URL = 'http://localhost:8001';

// These match the JSON shapes in api/app/schemas.py.
export interface Rider {
  id: number;
  name: string;
}

export interface NewRide {
  title: string;
  meetup: string;
  max_riders: number;
}

export interface Ride extends NewRide {
  id: number;
  riders: Rider[];
}

@Injectable({ providedIn: 'root' })
export class RidesApi {
  private http = inject(HttpClient);

  list() {
    return this.http.get<Ride[]>(`${API_URL}/rides`);
  }

  create(ride: NewRide) {
    return this.http.post<Ride>(`${API_URL}/rides`, ride);
  }

  join(rideId: number, name: string) {
    return this.http.post<Ride>(`${API_URL}/rides/${rideId}/join`, { name });
  }
}
