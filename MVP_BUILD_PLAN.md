# MVP Build Plan: Analog

## 1. Build Goal
Convert the approved MVP product scope into a build-ready implementation plan with clear feature modules, priorities, and release boundaries.

The goal is to make the next step straightforward:

`product spec -> architecture -> database -> API -> UI -> release`

## 2. Release Definition

### Release target
Private MVP for a small local test group such as:
- one college campus
- one neighborhood
- one known community group

### Release standard
The app does not need to be fully polished.
It does need to support the complete trust-meetup loop reliably.

## 3. Module Breakdown

### Module A: Authentication
Priority: P0

Purpose:
Let users create and access accounts safely.

Scope:
- signup
- login
- session handling
- logout
- basic password or OTP flow

Done when:
- a user can register and sign back in successfully

### Module B: User Profile
Priority: P0

Purpose:
Store the minimum identity and discovery information.

Scope:
- first name
- age range
- bio
- profile photo
- interests
- skills offered
- skills wanted

Done when:
- a user can create and edit a complete profile

### Module C: Human Verification Lite
Priority: P0

Purpose:
Add lightweight anti-fraud friction and a visible trust signal.

Scope:
- selfie upload or capture
- simple verification status flow
- verified badge
- duplicate-account friction using device or phone signals

Done when:
- a user can move from unverified to verified in the app flow

### Module D: Presence and Intent
Priority: P0

Purpose:
Make users discoverable only when intentionally active.

Scope:
- location permission
- current availability toggle
- active intent selection
- active visibility window

Done when:
- users appear in discovery only while active and with a selected intent

### Module E: Nearby Discovery
Priority: P0

Purpose:
Help users find relevant nearby people.

Scope:
- nearby feed
- distance calculation
- profile cards
- filters by intent
- visibility pause

Done when:
- a user can browse nearby verified users and open profiles

### Module F: Meetup Requests
Priority: P0

Purpose:
Turn browsing into actual meetup coordination.

Scope:
- send request
- accept
- decline
- expire stale requests
- choose suggested public meetup type or place
- track request status

Done when:
- two users can move from discovery to a scheduled meetup state

### Module G: Meetup Completion and Trust Stats
Priority: P0

Purpose:
Reward real-world action and build a trust history.

Scope:
- mark meetup completed
- double confirmation from both users
- increment meetup count
- increment skill-swap count when relevant
- account age display

Done when:
- completed meetups reliably update trust counters

### Module H: Safety Controls
Priority: P0

Purpose:
Give users basic protection and moderation support.

Scope:
- block user
- report user
- reason categories
- report notes
- backend review records

Done when:
- unsafe interactions can be reported and blocked immediately

### Module I: Admin Support
Priority: P1

Purpose:
Allow basic manual moderation in MVP testing.

Scope:
- view reports
- view flagged users
- review verification status

Done when:
- moderators can inspect issues without direct database access

### Module J: Lightweight Coordination
Priority: P1

Purpose:
Reduce failure between accepted request and actual meetup.

Scope:
- optional short note on meetup request
- rough time preference
- simple status updates

Done when:
- users can coordinate enough to meet without full chat

## 4. Priority Tiers

### P0: Required for MVP
- authentication
- user profile
- human verification lite
- presence and intent
- nearby discovery
- meetup requests
- meetup completion and trust stats
- safety controls

### P1: Strongly recommended for pilot usability
- admin support
- lightweight coordination

### P2: Post-MVP
- verified venues
- rich chat
- business partnerships
- social graph
- tokenized skill credits
- blockchain identity
- on-chain reputation

## 5. Feature Checklist by User Journey

### Journey 1: Join
- user registers
- user creates profile
- user uploads photo
- user verifies identity

### Journey 2: Go Active
- user grants location
- user chooses intent
- user becomes visible

### Journey 3: Discover
- user sees nearby cards
- user filters feed
- user opens another profile

### Journey 4: Request Meetup
- user sends request
- other user accepts or declines
- meetup gets scheduled

### Journey 5: Build Trust
- meetup happens
- both users confirm
- trust counters update

### Journey 6: Stay Safe
- user blocks suspicious account
- user reports harmful behavior

## 6. Suggested Build Order

### Phase 1: Foundation
- auth
- profile
- database setup
- media upload support

### Phase 2: Core Interaction
- location handling
- active presence
- intent selection
- nearby discovery

### Phase 3: Meetup Loop
- meetup request lifecycle
- completion confirmation
- trust counters

### Phase 4: Safety and Admin
- block/report
- report storage
- simple admin review tools

### Phase 5: Pilot Hardening
- edge cases
- feed empty states
- abuse prevention tweaks
- location/privacy tuning

## 7. Non-Functional Requirements for MVP

### Privacy
- location should be used only when actively participating
- avoid exposing exact coordinates publicly

### Reliability
- request state transitions must be consistent
- trust counters must not double-increment

### Performance
- nearby feed should load quickly for a small pilot geography

### Safety
- reporting and blocking must always work

### Simplicity
- every major action should take as few steps as possible

## 8. Build-Ready Scope Boundary
If time is tight, the minimum acceptable pilot includes only:

- auth
- profile
- verification lite
- intent selection
- nearby feed
- meetup request and accept
- meetup completion
- trust counters
- block/report

Anything beyond this is optional until the main meetup loop works cleanly.

## 9. Recommended Pilot Definition
Pilot success does not mean "many features."
Pilot success means:

- users understand the app quickly
- users feel enough trust to try it
- meetup requests actually happen
- at least some meetups get completed
- safety issues can be handled

## 10. Final Implementation Boundary
The first shippable product is:

> a lightweight mobile app for verified local users to meet intentionally and build trust through completed in-person interactions

That is the full build boundary for MVP.
