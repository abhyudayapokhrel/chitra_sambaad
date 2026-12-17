# Nepali Sign Language (NSL) Learning App — Project Context

> Audience: the dev team and any coding agent. Read this first. Status: **DRAFT v0.1** (items marked `[OPEN]` are undecided).

## 1. What We're Building
A mobile **learning app** for Nepali Sign Language. The learner performs a sign in front of the camera and gets **instant, specific, live feedback** (not just "right/wrong") so they actually improve.

## 2. Core Principles
1. **Learning over testing.** Feedback explains *what* is off (e.g. "raise your hands to chest level", "curl your index finger").
2. **Recognition, not categorization.** We evaluate a continuous live video stream frame by frame, tracking how the hands move over time. We are **not** classifying a single still image into a label.
3. **Context-aware.** Hand position is judged **relative to the body**, not just hand shape. Example: *Namaste* must be at chest area, not above or below.
4. **Simple first.** Smallest working version before extra features.

## 3. How It Works (Pipeline)
```
Camera frames
   → MediaPipe (hand landmarks + body pose landmarks)
   → Normalize (relative to shoulders/torso, scale-invariant)
   → Feature extraction (finger angles, hand-to-body position, motion over time)
   → Compare with reference sign definition
   → Per-aspect feedback (hand shape / position / movement) shown live
```

### Tracking signals
| Signal | Source | Used for |
|---|---|---|
| Hand landmarks (21 per hand) | MediaPipe Hands | Handshape, finger states |
| Body pose landmarks (shoulders, hips, face) | MediaPipe Pose | Body-relative placement (chest, face, etc.) |
| Landmark sequence over time | Frame buffer | Movement/dynamic signs |

### Feedback dimensions (per sign)
- **Handshape** — which fingers are extended/curled, finger angles
- **Location** — hand position relative to body zone (chest, chin, forehead, side…)
- **Movement** — direction/path for dynamic signs
- **Two-hand relation** — distance/orientation between hands (e.g. palms together)
- **Palm orientation** (facing camera / body / up / down). Included in v1, since it separates many similar signs. Derived from the 3D hand landmarks.

## 4. Tech Stack
- **App:** Flutter
- **ML:** MediaPipe (hand + pose) with TensorFlow Lite
- **Runtime:** on-device real-time inference
- **Platforms:** Android and iOS (single Flutter codebase).
- **Matching approach (provisional, recommended default): Hybrid.**
  - *Feedback engine = rule-based on landmarks.* Compares finger angles, body-relative location and movement against each sign's definition. Chosen because it can say *why* something is wrong, which a black-box model can't.
  - *Recognition model = small TFLite sequence model (later).* Used for quiz mode ("which sign did you make?") and to detect that a sign is being attempted. Not required for the first working version.
  - Build order: rules first, add the model once the dataset pipeline works.
- `[OPEN]` Flutter ↔ MediaPipe integration. Suggested: MediaPipe Tasks (Hand Landmarker + Pose Landmarker) running natively on Android/iOS, sending landmarks to Dart via platform channels. Evaluate existing Flutter plugins first; verify iOS support and frame rate.
- `[OPEN]` Performance target (e.g. ≥ 15 FPS on a mid-range Android phone).

## 5. Scope
- **Sign set for v1:** a mix of alphabet, numbers (0-10) and common words/greetings
- **Sign types:** both **static** (handshape held, e.g. alphabet/numbers) and **dynamic** (movement, e.g. many words/greetings)
- **Target learner:** **family members of deaf people** (hearing adults/relatives who want to communicate at home). Implications: prioritize practical everyday vocabulary (family, needs, greetings, emotions), beginner-friendly tone, short lessons, encouraging feedback.
- **Connectivity:** mostly offline. All camera tracking, feedback and lessons work without internet; online is only for content/model updates and syncing.
- **UI language:** Nepali and English, switchable by the user. All feedback strings must be localized (no hardcoded text).
- Initial example sign: **Namaste** (two hands, chest area)

> Note: because v1 mixes static and dynamic signs, the system needs two evaluation modes: a *pose check* (single moment) and a *sequence check* (movement over a short window of frames).

## 6. Data
- **Source of reference signs:** an existing NSL dataset.
- `[OPEN]` Which dataset exactly, its license, and whether it has video only or also landmarks/annotations. We will run MediaPipe over its videos to extract reference landmarks.
- `[OPEN]` Dataset coverage vs. our v1 sign list (gaps may need our own recordings, ideally verified by NSL experts/deaf community).
- **Sign definition format (proposed):** one JSON file per sign, bilingual text, so the rule engine and the UI both read the same source.

```json
{
  "id": "namaste",
  "name": { "ne": "नमस्ते", "en": "Namaste" },
  "type": "static",
  "hands": 2,
  "handshape": { "fingers": "all_extended", "palms": "touching" },
  "location": { "zone": "chest", "tolerance": "medium" },
  "movement": null,
  "tips": {
    "location_too_high": { "ne": "...", "en": "Lower your hands to your chest" },
    "location_too_low":  { "ne": "...", "en": "Raise your hands to your chest" }
  }
}
```

## 7. App Features (v1)
- Lesson list → pick a sign
- Demo (video/animation) of the sign
- **Live practice:** camera with real-time overlay and specific tips (handshape / location / movement)
- **Progress tracking:** signs learned, accuracy over time
- **Streaks:** daily practice streaks
- **Quizzes:** e.g. "perform this sign" and "which sign is this?"
- **Review:** revisit weak signs and past live-practice results
- Language switch (Nepali / English)
- Local storage of progress (works offline), optional sync when online `[OPEN]`

## 8. Non-Goals (for now)
- Full sentence translation
- Continuous conversational sign recognition

## 9. Open Questions Log
See `[OPEN]` items above; this section will list decisions as they're made.

## 10. Decision Log
| Date | Decision | Reason |
|---|---|---|
| 2026-12-17 | Flutter + MediaPipe + TFLite | Cross-platform, on-device real-time |
| 2026-12-17 | Body-relative position tracking is core | Signs like Namaste depend on location |
| 2026-12-17 | v1 covers alphabet + numbers + common words; static and dynamic signs | Broad enough to be useful for daily family communication |
| 2026-12-17 | Target learner: family of deaf people | Drives vocabulary and tone |
| 2026-12-17 | Mostly offline; Nepali/English switchable | Reliable on-device use; local audience |
| 2026-12-17 | Reference signs from an existing NSL dataset | Avoids recording everything ourselves |
| 2026-12-17 | Android + iOS | Single Flutter codebase |
| 2026-12-17 | Hybrid matching (rules for feedback, model for recognition later) | Explainable feedback first; recognition model once pipeline exists |
| 2026-12-17 | v1 features: progress, streaks, quizzes, review | Retention and real learning loop |
