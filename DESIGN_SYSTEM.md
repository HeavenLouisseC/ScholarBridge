# Scholar-Bridge — Unified Design System Specification

**Version:** 1.0.0  
**Status:** Active  
**Engine Reference:** `core/theme.py`  
**Target Environment:** Cross-platform (Android, Linux, macOS, Windows) via Kivy

---

## 1. Design Philosophy & Principles

The Scholar-Bridge Design System is built to balance the vibrancy of collegiate commerce with the trustworthiness required for financial escrow transactions.

1. **Trust by Design:** Financial data, escrow guarantees, and verified student identities are prominently highlighted with distinct badges and high-contrast indicators.
2. **Ergonomic Fluidity:** Fluid responsiveness from ultra-compact smartphones (320px width) to 1080p widescreen monitors. Centered containment on large viewports prevents horizontal scanning fatigue.
3. **WCAG 2.1 AA Compliance:** Minimum 4.5:1 contrast ratio on all body typography; minimum 3:1 on large text and interactive components.
4. **Token-Driven Architecture:** UI styles are defined in a single source of truth (`core/theme.py`) accessible across both Python and Kivy Lang (`.kv`).

---

## 2. Centralized Color Tokens (`core/theme.py`)

All colors are expressed as normalized 4-channel floats `(r, g, b, a)` ranging from `0.0` to `1.0`.

### 2.1 Brand & Accent Colors
| Token | Float Value `(r, g, b, a)` | Hex Equivalent | Semantic Purpose |
|---|---|---|---|
| `Theme.PRIMARY` | `(0.38, 0.40, 0.95, 1.0)` | `#6166F3` | Primary brand violet; call-to-actions, active navigation |
| `Theme.PRIMARY_DARK` | `(0.28, 0.30, 0.80, 1.0)` | `#474CCC` | Pressed button states, deep accents |
| `Theme.PRIMARY_LIGHT`| `(0.48, 0.52, 1.00, 1.0)` | `#7A85FF` | Active input border focus rings, glowing highlights |
| `Theme.ACCENT` | `(0.16, 0.77, 0.65, 1.0)` | `#29C4A6` | Secondary brand teal; highlights, badges |
| `Theme.ACCENT_MUTED` | `(0.16, 0.77, 0.65, 0.15)`| `#29C4A626` | Pill backgrounds, subtle badge fills |

### 2.2 Surface & Background Hierarchy
| Token | Float Value `(r, g, b, a)` | Hex Equivalent | Description & Use |
|---|---|---|---|
| `Theme.BACKGROUND` | `(0.06, 0.07, 0.09, 1.0)` | `#0F1217` | Base canvas background; high depth dark mode |
| `Theme.SURFACE_PRIMARY` | `(0.10, 0.11, 0.16, 1.0)` | `#1A1C29` | Primary card background, header surfaces, modals |
| `Theme.SURFACE_SECONDARY` | `(0.14, 0.16, 0.22, 1.0)` | `#242938` | Metric tiles, elevated containers, input backings |
| `Theme.SURFACE_INPUT` | `(0.08, 0.09, 0.13, 1.0)` | `#141721` | Inset form input fields, textareas |
| `Theme.SURFACE_HOVER` | `(0.18, 0.20, 0.28, 1.0)` | `#2E3347` | Hovered cards, toggled list items |
| `Theme.OVERLAY` | `(0.00, 0.00, 0.00, 0.75)` | `#000000BF` | Backdrop dimming behind modal dialogs |

### 2.3 Semantic Status Colors
| Token | Float Value `(r, g, b, a)` | Hex Equivalent | Semantic Role |
|---|---|---|---|
| `Theme.SUCCESS` | `(0.18, 0.78, 0.44, 1.0)` | `#2EC770` | Escrow secured, deposits, successful completions |
| `Theme.SUCCESS_MUTED` | `(0.18, 0.78, 0.44, 0.15)`| `#2EC77026` | Verified shield background, success pill chips |
| `Theme.WARNING` | `(0.96, 0.62, 0.24, 1.0)` | `#F59E3D` | Pending transactions, star ratings |
| `Theme.ERROR` | `(0.92, 0.30, 0.30, 1.0)` | `#EB4D4D` | Form validation failures, withdrawals, cancellations |
| `Theme.ERROR_MUTED` | `(0.92, 0.30, 0.30, 0.15)`| `#EB4D4D26` | Error message banners, heart favorite active fill |
| `Theme.INFO` | `(0.24, 0.60, 0.96, 1.0)` | `#3D99F5` | System notifications, information pills |

### 2.4 Text & Border Contrast Tokens
| Token | Float Value `(r, g, b, a)` | Contrast against BG | Usage |
|---|---|---|---|
| `Theme.TEXT_PRIMARY` | `(0.95, 0.96, 0.98, 1.0)` | **17.8:1** (AAA) | Card titles, headers, primary input text |
| `Theme.TEXT_SECONDARY` | `(0.72, 0.75, 0.82, 1.0)` | **10.2:1** (AAA) | Subtitles, field labels, metadata |
| `Theme.TEXT_MUTED` | `(0.48, 0.52, 0.62, 1.0)` | **4.8:1** (AA) | Timestamps, counter badges, helper hints |
| `Theme.TEXT_DISABLED` | `(0.30, 0.33, 0.42, 1.0)` | **2.2:1** | Inactive tabs, disabled past calendar dates |
| `Theme.BORDER_SUBTLE` | `(0.18, 0.20, 0.28, 0.8)` | N/A | Default card borders, list dividers |
| `Theme.BORDER_MEDIUM` | `(0.26, 0.29, 0.40, 1.0)` | N/A | Form input boundaries, active chip strokes |

---

## 3. Typography Scale & Hierarchy

All font sizes utilize scaled pixels (`sp`) to respect user operating-system accessibility text sizing settings.

| Scale Token | Size (`sp`) | Font Weight | Line Height | Usage |
|---|---|---|---|---|
| `Theme.FONT_TITLE_HERO` | `sp(22)` | Bold | 1.25 | Auth headline, top app bar brand |
| `Theme.FONT_TITLE_LARGE`| `sp(18)` | Bold | 1.30 | Modal titles, screen headlines, balance |
| `Theme.FONT_TITLE_MED` | `sp(15)` | Bold / SemiBold | 1.35 | Marketplace card title, section headers |
| `Theme.FONT_BODY` | `sp(13)` | Regular | 1.40 | Form input content, modal descriptions |
| `Theme.FONT_SUBTITLE` | `sp(11)` | SemiBold / Medium | 1.35 | Secondary metadata, dates, category pills |
| `Theme.FONT_CAPTION` | `sp(10)` | Medium | 1.30 | Timestamps, counter badges, microcopy |

---

## 4. Spacing, Elevation & Corner Radii

### 4.1 Spacing Scale
- `Theme.SPACING_XS` = `dp(4)`
- `Theme.SPACING_SM` = `dp(8)`
- `Theme.SPACING_MD` = `dp(12)`
- `Theme.SPACING_LG` = `dp(16)`
- `Theme.SPACING_XL` = `dp(24)`
- `Theme.SPACING_XXL` = `dp(32)`

### 4.2 Corner Radii
- `Theme.RADIUS_SM` = `dp(6)` (Badges, tags, small icons)
- `Theme.RADIUS_MD` = `dp(10)` (Form inputs, action buttons)
- `Theme.RADIUS_LG` = `dp(14)` (Marketplace cards, metric cards)
- `Theme.RADIUS_XL` = `dp(18)` (Modals, auth shell, bottom nav)
- `Theme.RADIUS_FULL` = `dp(999)` (Pill filters, circular user avatars)

---

## 5. Responsive Layout Architecture

To eliminate the "endless horizontal stretch" on widescreen desktops and "modal button clipping" on compact mobile phones, the layout engine introduces strict viewport clamping:

```
+-------------------------------------------------------------+
|                      Desktop Canvas                         |
|   +-----------------------------------------------------+   |
|   |         Centered Container Shell (Max 520dp)        |   |
|   |  +-----------------------------------------------+  |   |
|   |  | Top App Bar (Title, Navigation, Notification) |  |   |
|   |  +-----------------------------------------------+  |   |
|   |  |                                               |  |   |
|   |  | Active Screen Viewport (Scrollable Content)   |  |   |
|   |  |                                               |  |   |
|   |  +-----------------------------------------------+  |   |
|   |  | Bottom Floating Navigation Dock (Elevated)    |  |   |
|   |  +-----------------------------------------------+  |   |
|   +-----------------------------------------------------+   |
+-------------------------------------------------------------+
```

### Breakpoint Matrix
| Breakpoint | Width Clamping Rule | Modal Width Clamping | Navigation Presentation |
|---|---|---|---|
| **Mobile (< 600dp)** | `width: root.width` (100% fluid) | `min(root.width * 0.92, dp(420))` | Fixed bottom dock, 5 icons |
| **Tablet (600dp - 960dp)** | `width: min(root.width * 0.85, dp(520))` | `dp(480)` | Centered dock with max-width |
| **Desktop (> 960dp)** | `width: dp(520)`, `pos_hint: {'center_x': 0.5}` | `dp(500)` | Centered floating dock |

---

## 6. Reusable Component Catalog

### 6.1 `PrimaryButton`
- **Background:** `Theme.PRIMARY`
- **State Down:** `Theme.PRIMARY_DARK`
- **Radius:** `Theme.RADIUS_MD` (`dp(10)`)
- **Height:** Standard `dp(44)` (comfortable 44dp touch target)
- **Typography:** `Theme.FONT_BODY`, Bold, `Theme.TEXT_PRIMARY`

### 6.2 `FormInput`
- **Structure:** Label (`sp(12)` secondary text) + Input Box (`SURFACE_INPUT` background with `BORDER_MEDIUM` border).
- **Text Color:** High-contrast `TEXT_PRIMARY` (`#F2F5FA`).
- **Hint Text Color:** Accessible `TEXT_DISABLED` (`#4D546B`).
- **Support:** Single-line (`height: dp(68)`) and multi-line (`height: dp(110)`).

### 6.3 `EscrowBanner`
- **Purpose:** Reinforces trust and campus security on transaction and creation screens.
- **Styling:** Emerald green border (`Theme.SUCCESS`), subtle translucent fill (`SUCCESS_MUTED`), shield icon, and clear explanation of escrow locks.

### 6.4 `EmptyStateWidget`
- **Purpose:** Eliminates the zero-result blank screen anti-pattern across searches, inbox tabs, and service directories.
- **Components:** Centered icon badge, bold headline (`Theme.TEXT_PRIMARY`), explanatory subheadline (`Theme.TEXT_SECONDARY`), and an actionable button (`Theme.PRIMARY` reset or browse trigger).

### 6.5 `DynamicProduct` & `DynamicService` Cards
- **Dimensions:** Fixed height card with generous padding (`dp(12)`).
- **Badge Elements:** Escrow verified pill, price tag in brand violet, category pill chip.
- **Interactive Triggers:** Wishlist heart button with toggle state (`is_favorited`), card touch feedback animation.

### 6.6 Modal Dialogs (`ModalView`)
- **Backdrop:** Semi-transparent scrim (`Theme.OVERLAY`, `0, 0, 0, 0.75`).
- **Height Clamping:** Always clamped to `min(app.root.height * 0.88, dp(600))` with internal `ScrollView` to guarantee action buttons never get clipped on mobile viewports.
- **Header:** Sticky or top-anchored title + close button.
- **Footer:** Fixed bottom action bar (Cancel / Confirm).
