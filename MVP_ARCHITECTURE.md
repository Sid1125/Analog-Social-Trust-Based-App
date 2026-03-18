# MVP Architecture: Analog

## 1. Architecture Goal
Design a practical architecture for the MVP that is:
- fast to build
- easy to test with a small pilot group
- safe enough for real-world meetup flows
- simple to extend later with verified venues, richer moderation, and blockchain-based trust

The architecture should optimize for shipping the core loop first:

`verify -> go active -> discover nearby users -> request meetup -> complete meetup -> update trust`

## 2. Recommended Tech Stack

### Mobile App
Recommended:
- `Flutter`

Why:
- one codebase for Android and iOS
- fast MVP iteration
- good support for location, camera, maps, and notifications
- strong fit for student-team speed

Alternative:
- `React Native`

### Backend API
Recommended:
- `FastAPI`

Why:
- fast to build
- clean API design
- strong validation with Pydantic
- easy integration with async workflows and modern Python tooling

### Database
Recommended:
- `PostgreSQL`

Why:
- reliable relational model for meetup and trust workflows
- strong support for geospatial extensions later
- easy migration path as the product grows

### Auth
Recommended:
- JWT-based auth with phone or email login

For MVP:
- start with email + password or OTP
- phone login can be added if needed for stronger anti-abuse

### File Storage
Recommended:
- `Supabase Storage` or `Cloudinary`

Used for:
- profile photos
- verification selfies

### Maps and Location
Recommended:
- Google Maps Platform

Used for:
- place suggestions
- basic reverse geocoding
- public meetup spot hints

### Notifications
Recommended:
- Firebase Cloud Messaging

Used for:
- meetup request received
- meetup accepted
- emergency/SOS follow-up hooks later

### Admin Panel
Recommended for MVP:
- simple internal web dashboard in the same backend project
or
- direct admin endpoints plus basic frontend later

## 3. High-Level System Design

### Main components
1. Mobile client
2. API backend
3. PostgreSQL database
4. File storage
5. Notification service
6. Maps/location service

### Core principle
Keep the backend modular, but deploy as one application for MVP.

This means:
- one backend service
- one relational database
- one mobile app

Do not split into microservices yet.

## 4. Logical Backend Modules

### A. Auth Module
Responsibilities:
- register user
- login user
- manage sessions/tokens
- enforce authenticated access

### B. User Module
Responsibilities:
- profile creation
- profile edits
- interests and skills metadata
- account state

### C. Verification Module
Responsibilities:
- receive selfie or verification media
- track verification status
- expose verified badge state
- store verification review metadata

### D. Presence Module
Responsibilities:
- mark user active or inactive
- update current location snapshot
- store selected intent
- control discoverability window

### E. Discovery Module
Responsibilities:
- query nearby active users
- filter by distance and intent
- return safe profile previews

### F. Meetup Module
Responsibilities:
- create meetup request
- accept or decline request
- store status transitions
- capture scheduled place and time preference
- complete meetup after double confirmation

### G. Trust Module
Responsibilities:
- compute and store trust counters
- expose completed meetup count
- expose skill-swap count
- expose account age and safety-related profile signals

### H. Safety Module
Responsibilities:
- block user
- report user
- store safety incidents
- expose emergency support entry points
- generate admin review queue

### I. Admin Module
Responsibilities:
- inspect reports
- review flagged users
- review verification states

## 5. Architecture Diagram

```mermaid
flowchart TD
    A["Mobile App (Flutter)"] --> B["FastAPI Backend"]
    B --> C["PostgreSQL"]
    B --> D["File Storage"]
    B --> E["Firebase Cloud Messaging"]
    B --> F["Google Maps / Places API"]

    B --> G["Auth Module"]
    B --> H["User Module"]
    B --> I["Verification Module"]
    B --> J["Presence Module"]
    B --> K["Discovery Module"]
    B --> L["Meetup Module"]
    B --> M["Trust Module"]
    B --> N["Safety Module"]
    B --> O["Admin Module"]
```

## 6. Client-Side App Structure

### Suggested app sections
- onboarding
- auth
- profile setup
- verification
- active intent
- nearby feed
- meetup requests
- safety/emergency
- settings

### State approach
Recommended:
- simple feature-based state management

For Flutter:
- `Riverpod` or `Bloc`

Keep it simple. Avoid overengineering frontend architecture for MVP.

## 7. Key Data Flow

### Flow A: User activation
1. App registers user through auth module
2. User profile is created
3. Verification media is uploaded
4. Verification status is marked
5. User sets active intent
6. Presence module marks user discoverable

### Flow B: Nearby discovery
1. App sends current user location
2. Presence module stores current active location snapshot
3. Discovery module returns nearby active verified users
4. App renders cards with trust signals

### Flow C: Meetup request
1. User sends request from another profile
2. Meetup module creates meetup request record
3. Target user receives notification
4. Target user accepts or declines
5. Meetup state changes are persisted

### Flow D: Meetup completion
1. Both users confirm meetup completion
2. Meetup module validates double confirmation
3. Trust module increments counters once
4. Updated trust stats are returned to both users

### Flow E: Emergency help
1. User opens emergency assist during an active meetup
2. App surfaces `112` dial action and meetup context
3. Safety module stores SOS event if triggered
4. Future versions may notify trusted venue or emergency contacts

## 8. Privacy and Safety Architecture Decisions

### Location privacy
- store approximate active-use location for discovery
- do not expose exact coordinates to other users
- show relative distance, not precise map pin of the other user

### Verification privacy
- separate verification media from public profile data
- limit access to verification assets to backend/admin only

### Emergency design
- emergency actions must be available from the meetup state
- emergency actions should not depend on chat or complex UI

### Trust design
- trust is based on confirmed meetup events
- trust counters must update atomically to prevent duplication

## 9. Deployment Shape

### MVP deployment recommendation
- mobile app for pilot users
- one FastAPI backend
- one PostgreSQL database
- one managed storage provider

### Suggested environments
- local
- staging
- production

### Infrastructure recommendation
For student-friendly speed:
- backend on Render, Railway, or similar
- PostgreSQL managed database
- storage via Supabase or Cloudinary

## 10. What Not To Build Yet
Do not add these to the architecture now:
- microservices
- Kafka or message queues
- blockchain nodes
- smart contracts
- full event streaming
- advanced ML ranking
- full realtime chat stack

These can all wait until the product proves usage.

## 11. Final Architecture Decision
Build the MVP as:

> a single mobile app backed by one modular FastAPI service, one PostgreSQL database, and managed third-party services for storage, maps, and notifications

This gives the fastest path to a usable pilot without painting us into a corner for future versions.
