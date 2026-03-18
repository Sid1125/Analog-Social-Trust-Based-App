# MVP Scope: Trust-Based Anti-Loneliness App

## Working Product Name
`Analog`

## 1. MVP Goal
Build a mobile-first app that helps people safely meet real humans nearby for low-pressure social interaction.

The MVP should prove one core behavior:

> A verified user can discover nearby people, understand their intent, request a meetup, complete it, and build trust over time.

This is not a general social network in version one. It is a local interaction product with a trust layer.

## 2. Target User
Primary target user:

- College students and young professionals in dense urban areas
- People who want real-world connection, not endless chatting
- Users open to coffee chats, study sessions, walks, or simple skill exchange

Early user profile:

- Age 18-30
- Comfortable with location sharing during active use
- Already uses apps like WhatsApp, Bumble BFF, Meetup, or Discord
- Wants safer and more intentional ways to meet people nearby

## 3. Core User Problem
People want to meet others nearby, but current options have major gaps:

- too many fake or low-trust profiles
- unclear intent from strangers
- too much passive messaging and not enough actual meetups
- no simple way to judge whether someone is safe and active in real life

## 4. MVP Value Proposition
`Analog` helps users meet nearby real people with clear intent and visible trust signals.

The first version should answer these questions immediately:

- Is this person real?
- Why are they here right now?
- Have they actually met people through the app before?
- Can I safely suggest a meetup?

## 5. MVP Must-Have Features

### A. Authentication and Profile
- Phone number or email signup
- Basic profile with:
  - name
  - age range
  - short bio
  - profile photo
  - selected interests
  - selected intents

### B. Human Verification Lite
- Selfie capture with liveness-style flow placeholder
- Verified badge after completion of basic verification flow
- Device-bound account checks to reduce duplicate abuse

Note:
The MVP does not need production-grade biometric infrastructure. It only needs a lightweight trust gate for early testing.

### C. Nearby Discovery
- Show users within a configurable local radius
- Sort by distance plus recent activity
- Show limited profile preview:
  - first name
  - distance
  - current intent
  - interests
  - meetup count
  - verified status

### D. Intent-Based Presence
Users choose why they are available right now.

Initial intent set:
- Coffee chat
- Study together
- Walk
- Skill swap
- Workout

This is important because it removes ambiguity and makes matching more natural.

### E. Meetup Request Flow
- Send meetup request
- Accept or decline request
- Share a suggested public place
- Mark meetup as completed by both users

### F. Trust Signals
- Verified human badge
- Number of completed meetups
- Number of completed skill swaps
- Account age

The MVP should avoid public ratings at first to reduce toxicity and moderation burden.

### G. Safety Basics
- Report user
- Block user
- Public-place meetup recommendation
- Emergency SOS action inside active meetup flow
- Quick dial for emergency help such as `112`
- Quick share of live meetup context during emergency:
  - other user's name
  - meetup status
  - selected place
- Basic moderation/admin review support in backend design

Note:
Emergency features in MVP should stay simple and reliable. The first version should prioritize one-tap emergency action and fast access to local emergency calling over complex safety workflows.

## 6. Strictly Out of Scope for MVP
These ideas are good, but they should not be in the first release:

- blockchain identity or wallet integration
- on-chain reputation
- tokenized skill credits
- local business partnerships dashboard
- promoted venues
- group events
- audio/video calling
- advanced recommendation engine
- follower/following social graph
- public feed or content timeline
- community forums
- full reputation star ratings
- end-to-end encrypted messaging

## 7. MVP User Flows

### Flow 1: Join and Verify
1. User signs up
2. User completes profile
3. User completes human verification lite
4. User becomes discoverable

### Flow 2: Find Nearby Person
1. User enables location during active use
2. User selects current intent
3. User browses nearby verified users
4. User opens a profile and checks trust signals

### Flow 3: Request Meetup
1. User sends meetup request
2. Other user accepts
3. Both choose or confirm a public meetup spot
4. Meetup is marked scheduled

### Flow 4: Complete Meetup
1. Both users confirm meetup happened
2. Meetup count increases
3. Optional skill-swap count increases if relevant

### Flow 5: Handle Unsafe Experience
1. User blocks or reports another user
2. Report is stored for admin review

### Flow 6: Emergency During Meetup
1. User opens emergency safety action from meetup flow
2. User can trigger SOS
3. User can quickly dial `112`
4. App surfaces meetup context to help the user act fast

## 8. What Makes This MVP Different
The product is not competing on entertainment.
It is competing on trust and action.

Key differentiators:
- nearby real humans instead of passive scrolling
- clear social intent instead of vague messaging
- visible real-world participation count instead of vanity metrics
- trust-first design without making identity verification too heavy

## 9. MVP Success Metrics
The first version should be judged by behavior, not downloads.

Primary metrics:
- percentage of signed-up users who complete verification
- percentage of verified users who set an intent
- meetup request rate
- meetup acceptance rate
- completed meetup rate

Secondary metrics:
- number of reports per 100 users
- repeat weekly active users
- skill-swap usage share

## 10. Recommended Version Boundaries

### MVP v0
- auth
- profile
- human verification lite
- location-based discovery
- intents
- meetup requests
- meetup completion
- trust stats
- report/block
- SOS and emergency quick-dial support

### v1.1
- verified venues
- lightweight in-app chat
- schedule availability windows
- admin moderation dashboard
- venue-assisted emergency support
- emergency help entry points for trusted venues

### v1.2
- skill credit system
- local business partnerships
- venue recommendations

### v2
- DID or blockchain-based identity proofs
- portable reputation
- time-credit tokens

## 11. Final Scope Decision
The MVP is:

> A proximity-based mobile app where verified nearby users can meet for specific intents and build trust through completed real-world interactions.

If a feature does not directly help users discover, trust, request, or complete a meetup, it should wait until after MVP.

Exception:
Core emergency safety actions such as SOS and emergency calling are part of the MVP because they directly support safe real-world interaction.
