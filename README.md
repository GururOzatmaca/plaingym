# Gym Tracker

A gym plan + tracker for people who go to the gym.

Live demo: https://gym-tracker-theta-rouge.vercel.app

<p>
  <img src="docs/screenshots/plan.png" width="260" alt="Week plan with logged days and exercises">
  <img src="docs/screenshots/muscle-map.png" width="260" alt="Body muscle coverage map">
</p>

- Upper-body Push/Pull plan, 4 or 3 days a week, with sets, reps and RIR per exercise.
- Tap a day to log it; front/back body map fills in with weighted hard sets per muscle.
- Good / Low / Lacking status per muscle; the log resets every Monday.
- Offline PWA, no account, no server; state stays in `localStorage`.
- Not medical advice.

## Build and run

```sh
python3 src/make.py && python3 -m http.server 8000
```

Open http://localhost:8000. Any static host can serve the repository root.

MIT, see `LICENSE`. Third-party assets (body map MIT, Anton and Inter fonts OFL 1.1) keep their own licences, see `licenses/`.
