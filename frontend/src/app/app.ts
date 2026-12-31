// The page's brain: what it remembers, and what happens on each click.
import { HttpErrorResponse } from '@angular/common/http';
import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { NewRide, Ride, RidesApi } from './rides';

@Component({
  selector: 'app-root',
  imports: [FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App implements OnInit {
  private api = inject(RidesApi);

  // A signal is a value the page watches. Change it and the page updates.
  rides = signal<Ride[]>([]);
  message = signal('');

  // Computed values work themselves out again whenever rides changes.
  riderCount = computed(() => this.rides().reduce((sum, ride) => sum + ride.riders.length, 0));
  spotsLeft = computed(() => this.rides().reduce((sum, ride) => sum + ride.max_riders, 0) - this.riderCount());

  // These are tied to the boxes people type in.
  name = '';
  newRide: NewRide = { title: '', meetup: '', max_riders: 5 };

  ngOnInit() {
    this.loadRides();
  }

  loadRides() {
    this.api.list().subscribe({
      next: (rides) => this.rides.set(rides),
      error: (err) => this.showError(err),
    });
  }

  postRide() {
    this.api.create(this.newRide).subscribe({
      next: (ride) => {
        this.message.set(`Posted "${ride.title}"`);
        this.newRide = { title: '', meetup: '', max_riders: 5 };
        this.loadRides();
      },
      error: (err) => this.showError(err),
    });
  }

  joinRide(ride: Ride) {
    this.api.join(ride.id, this.name).subscribe({
      next: (ride) => {
        this.message.set(`Joined "${ride.title}"`);
        this.loadRides();
      },
      error: (err) => this.showError(err),
    });
  }

  showError(err: HttpErrorResponse) {
    if (err.status === 0) {
      this.message.set('Cannot reach the API. Is it running on port 8001?');
    } else if (typeof err.error?.detail === 'string') {
      // The text from raise HTTPException(409, "...") in main.py.
      this.message.set(err.error.detail);
    } else {
      this.message.set('Please check what you typed and try again.');
    }
  }
}
