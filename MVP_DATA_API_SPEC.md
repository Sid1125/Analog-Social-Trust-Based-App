# MVP Data and API Spec: Analog

## 1. Goal
Define the initial database entities and API surface for the MVP so backend implementation can start cleanly.

This spec is intentionally lean.
Only entities and endpoints required for the MVP meetup and safety loop are included.

## 2. Core Database Entities

### A. users
Purpose:
Account identity and authentication linkage.

Key fields:
- `id`
- `email`
- `phone_number` nullable
- `password_hash` or auth provider reference
- `status` (`active`, `suspended`, `deleted`)
- `created_at`
- `updated_at`

### B. user_profiles
Purpose:
Public-facing profile information.

Key fields:
- `user_id`
- `first_name`
- `age_range`
- `bio`
- `profile_photo_url`
- `account_visibility` (`visible`, `hidden`)
- `created_at`
- `updated_at`

### C. user_interests
Purpose:
Store selected interests.

Key fields:
- `id`
- `user_id`
- `interest_name`

### D. user_skills
Purpose:
Store offered and wanted skills.

Key fields:
- `id`
- `user_id`
- `skill_name`
- `skill_type` (`offered`, `wanted`)

### E. verification_records
Purpose:
Track human verification state.

Key fields:
- `id`
- `user_id`
- `verification_status` (`pending`, `verified`, `rejected`)
- `selfie_asset_url`
- `review_notes` nullable
- `verified_at` nullable
- `created_at`

### F. active_presence
Purpose:
Track current discoverability state.

Key fields:
- `id`
- `user_id`
- `is_active`
- `intent` (`coffee_chat`, `study_together`, `walk`, `skill_swap`, `workout`)
- `latitude`
- `longitude`
- `location_precision_meters` nullable
- `visible_until`
- `updated_at`

Implementation note:
We may later switch to a geospatial column, but simple latitude/longitude is enough for MVP.

### G. meetup_requests
Purpose:
Track meetup lifecycle.

Key fields:
- `id`
- `requester_user_id`
- `recipient_user_id`
- `intent`
- `message` nullable
- `time_preference` nullable
- `suggested_place_name` nullable
- `status` (`pending`, `accepted`, `declined`, `expired`, `completed`, `cancelled`)
- `accepted_at` nullable
- `scheduled_for` nullable
- `created_at`
- `updated_at`

### H. meetup_confirmations
Purpose:
Allow double confirmation before trust updates.

Key fields:
- `id`
- `meetup_request_id`
- `user_id`
- `confirmed_completed`
- `confirmed_at`

### I. trust_stats
Purpose:
Fast read model for trust signals.

Key fields:
- `user_id`
- `completed_meetup_count`
- `completed_skill_swap_count`
- `report_count_visible` optional future
- `updated_at`

### J. blocks
Purpose:
Prevent unsafe or unwanted interactions.

Key fields:
- `id`
- `blocker_user_id`
- `blocked_user_id`
- `created_at`

### K. reports
Purpose:
Track abuse, safety, and moderation issues.

Key fields:
- `id`
- `reporter_user_id`
- `reported_user_id`
- `meetup_request_id` nullable
- `reason_code`
- `notes` nullable
- `status` (`open`, `reviewing`, `closed`)
- `created_at`

### L. sos_events
Purpose:
Store emergency safety actions triggered from the app.

Key fields:
- `id`
- `user_id`
- `meetup_request_id` nullable
- `event_type` (`sos_opened`, `emergency_dial_started`)
- `notes` nullable
- `created_at`

## 3. Core Entity Relationships

- one `users` row has one `user_profiles` row
- one `users` row can have many `user_interests`
- one `users` row can have many `user_skills`
- one `users` row can have many `verification_records`
- one `users` row has zero or one current `active_presence`
- one `meetup_requests` row belongs to one requester and one recipient
- one `meetup_requests` row can have two `meetup_confirmations`
- one `users` row has one `trust_stats` row
- one `users` row can block many users
- one `users` row can create many `reports`
- one `users` row can create many `sos_events`

## 4. API Design Principles

### Principle 1
Keep endpoints resource-oriented and simple.

### Principle 2
Do not expose sensitive verification or exact location data publicly.

### Principle 3
Use explicit state transitions for meetup flows.

### Principle 4
Treat safety actions as high-priority endpoints.

## 5. Initial API Endpoints

### Auth

#### `POST /auth/register`
Create account.

#### `POST /auth/login`
Authenticate user.

#### `POST /auth/logout`
Invalidate current session if needed.

#### `GET /auth/me`
Return authenticated user summary.

### Profile

#### `GET /profile/me`
Return current user profile.

#### `PUT /profile/me`
Create or update current user profile.

#### `GET /users/{userId}`
Return public profile view for discovery context.

### Verification

#### `POST /verification/start`
Create verification record.

#### `POST /verification/upload-selfie`
Upload selfie or return signed upload target.

#### `GET /verification/me`
Return current verification status.

### Presence

#### `PUT /presence/me`
Set active visibility, intent, and current location snapshot.

#### `GET /presence/me`
Return active presence state.

#### `POST /presence/me/pause`
Pause discoverability.

### Discovery

#### `GET /discovery/nearby`
Query nearby active users.

Suggested filters:
- `lat`
- `lng`
- `radiusKm`
- `intent`

### Meetup Requests

#### `POST /meetups`
Create a meetup request.

#### `GET /meetups`
Return meetup requests relevant to current user.

#### `GET /meetups/{meetupId}`
Return meetup details.

#### `POST /meetups/{meetupId}/accept`
Accept request.

#### `POST /meetups/{meetupId}/decline`
Decline request.

#### `POST /meetups/{meetupId}/cancel`
Cancel request.

#### `POST /meetups/{meetupId}/confirm-completed`
Confirm meetup completion for current user.

### Trust

#### `GET /trust/me`
Return current user trust stats.

#### `GET /trust/{userId}`
Return public trust stats for profile preview.

### Safety

#### `POST /safety/block`
Block another user.

#### `POST /safety/report`
Report another user.

#### `POST /safety/sos`
Record that SOS was triggered.

#### `POST /safety/emergency-dial`
Record that emergency dialing was initiated from the app.

### Admin

#### `GET /admin/reports`
List reports for moderation.

#### `GET /admin/reports/{reportId}`
Get report detail.

#### `POST /admin/reports/{reportId}/status`
Update moderation status.

#### `GET /admin/verifications`
List verification records needing review.

## 6. Important Business Rules

### Rule A: Nearby discovery requires active presence
Users should only appear in nearby results when:
- verified or verification-approved for pilot rules
- active presence is enabled
- visibility has not expired
- user is not blocked by the viewer

### Rule B: Meetup completion requires two confirmations
Trust counters should only increment once both users confirm completion.

### Rule C: Skill-swap counter only increments for `skill_swap` intent
This prevents bad data in trust stats.

### Rule D: Blocked users should be excluded from discovery and meetup actions
This needs to be enforced at query and mutation level.

### Rule E: SOS and emergency dial should be callable even if other flows are partially broken
Safety endpoints should be resilient and minimal.

## 7. Suggested First Migration Order
1. users
2. user_profiles
3. user_interests
4. user_skills
5. verification_records
6. active_presence
7. meetup_requests
8. meetup_confirmations
9. trust_stats
10. blocks
11. reports
12. sos_events

## 8. Final Technical Boundary
This schema and API set are enough to implement the MVP without prematurely adding chat, venues, tokens, or blockchain.
