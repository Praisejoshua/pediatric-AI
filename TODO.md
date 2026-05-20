# TODO - Emergency Signal Feature

## Plan (MVP)

- [x] Add `EmergencyAlert` model to store emergency events.
- [x] Add Django views: trigger emergency (POST) + emergency feed (GET).
- [x] Add URL routes for emergency endpoints.

- [ ] Update `dashboard.html` with an Emergency button + notifications panel.

- [ ] Update `static/js/main.js` to POST trigger and fetch/poll the feed.
- [ ] Update `static/css/style.css` for emergency UI styling.
- [ ] Create and run migrations.
- [ ] Run server and test the full flow.
