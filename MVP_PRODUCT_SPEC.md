# MVP Product Spec: Analog

## 1. Product Statement
`Analog` is a trust-first, location-aware social app that helps verified users meet nearby people for intentional real-world interaction.

The MVP is successful if a new user can:
- join quickly
- feel safe enough to participate
- understand who is nearby and why
- request a meetup with low friction
- complete a meetup and build visible trust

## 2. Core MVP Jobs To Be Done

### User job 1
"I want to see real people nearby who are actually open to meeting."

### User job 2
"I want to know enough about someone to decide whether I should meet them."

### User job 3
"I want a simple way to suggest a meetup without awkward small talk."

### User job 4
"I want the app to reward real participation, not fake popularity."

## 3. User Roles

### Standard user
Can sign up, verify, browse, request meetups, complete meetups, block, report, and trigger emergency safety actions.

### Admin or moderator
Only needed at backend level for MVP support.
Can review reports and user flags.

No business accounts in MVP.

## 4. Primary Screens

### Screen 1: Onboarding
Purpose:
Create account and explain the app simply.

Must include:
- signup/login
- short product explanation
- permission education for location and camera

Success condition:
User reaches profile setup.

### Screen 2: Profile Setup
Purpose:
Collect the minimum information needed for discovery and trust.

Fields:
- first name
- age range
- profile photo
- short bio
- interests
- optional skills offered
- optional skills wanted

Success condition:
User profile is complete enough to continue.

### Screen 3: Human Verification
Purpose:
Add a lightweight trust gate.

Must include:
- selfie capture
- simple liveness-style interaction placeholder
- verification result state

Success condition:
User earns verified status or is marked pending review.

### Screen 4: Intent Selector
Purpose:
Let user declare why they are available right now.

Initial intents:
- coffee chat
- study together
- walk
- skill swap
- workout

Optional fields:
- available for next X hours
- preferred meetup type

Success condition:
User becomes visible in discovery with an active intent.

### Screen 5: Nearby Feed
Purpose:
Show nearby people in a low-noise, action-oriented format.

Each card should show:
- first name
- distance
- verified badge
- current intent
- top interests
- completed meetup count
- completed skill-swap count if available

Actions:
- open profile
- filter by intent
- pause visibility

Success condition:
User finds relevant nearby profiles.

### Screen 6: User Profile View
Purpose:
Help user decide whether to request a meetup.

Must show:
- profile basics
- intent
- trust stats
- interests
- offered/wanted skills
- account age

Actions:
- send meetup request
- block
- report

Success condition:
User can make a confident decision.

### Screen 7: Meetup Request
Purpose:
Turn discovery into action.

Must include:
- selected intent
- suggested public-place option
- optional short message
- time preference

Actions:
- send
- cancel

Success condition:
Request is created.

### Screen 8: Requests Inbox
Purpose:
Let users manage incoming and outgoing meetup requests.

States:
- pending
- accepted
- declined
- expired
- completed

Actions:
- accept
- decline
- confirm meetup details
- mark completed

Success condition:
Users can progress the meetup without needing a full chat app.

### Screen 9: Safety and Reporting
Purpose:
Give users immediate control when something feels wrong.

Must include:
- block user
- report reason categories
- optional notes
- SOS action
- emergency quick dial such as `112`
- visible meetup context during emergency flow

Success condition:
Unsafe behavior can be captured quickly.

### Screen 10: Emergency Assist
Purpose:
Help the user act immediately if a meetup feels unsafe or becomes dangerous.

Must include:
- one-tap SOS
- quick dial for `112`
- current meetup context
- selected place details if available

Future-ready extension:
- contact trusted venue staff for help when venue support exists in later versions

Success condition:
The user can reach emergency help or take immediate protective action in seconds.

## 5. Core User Flows

### Flow A: New User Activation
1. User signs up
2. User completes profile
3. User completes verification
4. User selects active intent
5. User enters nearby feed

This is the most important onboarding flow.

### Flow B: Discovery to Request
1. User browses nearby feed
2. User filters by intent if needed
3. User opens a profile
4. User checks trust signals
5. User sends meetup request

This is the main value-delivery flow.

### Flow C: Request to Completed Meetup
1. Other user receives request
2. Other user accepts or declines
3. Both confirm a public place and rough time
4. Meetup happens offline
5. Both mark meetup as completed
6. Trust counters update

This is the core trust-building loop.

### Flow D: Skill-Swap Variant
1. User selects `skill swap` intent
2. User profile highlights offered and wanted skills
3. Users arrange a skill-focused meetup
4. Completed skill-swap count updates

This is a secondary vertical, not the primary app behavior.

### Flow E: Safety Intervention
1. User encounters suspicious profile or bad interaction
2. User blocks or reports
3. System stores safety event
4. Admin reviews later

### Flow F: Emergency During Meetup
1. User opens emergency assist from an active meetup
2. User taps SOS or emergency quick dial
3. App shows key meetup details for fast action
4. In future versions, the user may also alert trusted venue staff directly

## 6. Feature Boundaries

### Included in MVP
- account creation
- basic profile
- lightweight verification
- active intent
- nearby user discovery
- user profile view
- meetup request lifecycle
- completed meetup counter
- completed skill-swap counter
- report and block
- SOS and emergency quick-dial support

### Excluded from MVP
- direct messaging system with rich chat
- algorithmic social feed
- group meetups
- event hosting
- venue booking
- business dashboards
- advanced scoring and reviews
- blockchain wallets
- smart contracts
- token rewards
- friend graph
- content creation features

Not excluded, but deferred to a later release:
- trusted venue emergency escalation
- venue staff help requests

## 7. Important Product Rules

### Rule 1: Users are only visible when actively available
This keeps the app intentional and reduces passive browsing.

### Rule 2: Trust is based on actions, not popularity
No likes, followers, or vanity counters in MVP.

### Rule 3: Public place bias by design
The app should encourage first meetings in public spaces.

### Rule 3A: Safety actions must always be reachable
Emergency help should never be buried behind multiple screens during an active meetup.

### Rule 4: Messaging is minimal in MVP
We should not build a full chat system unless necessary.
Meetup requests and lightweight coordination are enough.

### Rule 5: Verification should reduce abuse, not block growth
Use a reasonable trust gate, not heavy identity friction.

## 8. MVP Acceptance Criteria
The MVP is ready when all of the following are true:

- a user can create an account and a basic profile
- a user can become verified through the MVP verification flow
- a user can set an active intent and become visible nearby
- another user can discover that profile
- another user can send a meetup request
- the request can be accepted or declined
- both users can mark the meetup as completed
- trust counters update correctly
- users can block and report each other
- users can quickly access SOS and emergency dialing during an active meetup

## 9. Product Risks To Watch

### Risk 1: Empty feed problem
If not enough nearby users exist, discovery feels dead.

Mitigation:
Use campus or neighborhood-first rollout.

### Risk 2: Over-verification friction
If signup feels invasive, users will leave.

Mitigation:
Keep verification lightweight in MVP.

### Risk 3: Safety concerns
Meeting strangers is inherently high trust.

Mitigation:
Public-place defaults, reporting, trust stats, and emergency assistance entry points.

### Risk 4: Scope creep
This product idea naturally invites too many features.

Mitigation:
Ship the meetup loop first.

## 10. Final Product Definition for Build Phase
The MVP is a mobile app with one strong loop:

`verify -> show intent -> discover nearby humans -> request meetup -> complete meetup -> increase trust`

Supporting safety systems such as SOS and emergency calling are also core to the MVP because the product involves real-world meetups.
