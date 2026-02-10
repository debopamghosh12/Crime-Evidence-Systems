# Design Document
# Crime Evidence Management System

**Version:** 1.0  
**Last Updated:** February 10, 2026  
**Design Lead:** Product Design Team  
**Status:** Design System Definition

---

## Table of Contents

1. [Design Philosophy](#design-philosophy)
2. [Color System](#color-system)
3. [Typography](#typography)
4. [Layout Structure](#layout-structure)
5. [Component Library](#component-library)
6. [User Flows](#user-flows)
7. [Screen Designs](#screen-designs)
8. [Responsive Behavior](#responsive-behavior)
9. [Accessibility](#accessibility)
10. [Design Tokens](#design-tokens)

---

## 1. Design Philosophy

### Core Principles

**Trust Through Transparency**
- Visual indicators for verification status (verified, pending, tampered)
- Clear chain-of-custody timelines
- Immutable record badges and cryptographic proof displays

**Professional Authority**
- Dark, sophisticated interface conveying security and seriousness
- Law enforcement-friendly color palette
- Minimal distractions, maximum focus on evidence integrity

**Efficiency First**
- Streamlined workflows with minimal clicks
- Quick-access dashboards tailored by role
- Progressive disclosure of complex information

**Credibility & Confidence**
- Blockchain-inspired visual language (interconnected nodes, secure locks)
- Visual hierarchy emphasizing evidence authenticity
- Cryptographic hash displays and verification badges

### Design Inspiration

The design draws from:
- **Blockchain UIs:** Modern, tech-forward aesthetics with glowing accents
- **Forensic Tools:** Clinical precision, data-dense interfaces
- **Government Portals:** Professional, accessible, trustworthy
- **Fintech Apps:** Secure transaction flows, verification patterns

---

## 2. Color System

### Primary Palette

```
Primary Blue (Trust & Authority)
- Primary 900: #0A1628 (Deep Navy - Main backgrounds)
- Primary 800: #1A2942 (Navy - Secondary backgrounds)
- Primary 700: #2A3F5F (Medium Navy - Cards, panels)
- Primary 600: #3D5A80 (Slate Blue - Borders, dividers)
- Primary 500: #5B7C99 (Steel Blue - Inactive states)
- Primary 400: #7B9BB3 (Light Steel - Text secondary)
- Primary 300: #9BB5CC (Pale Blue - Disabled elements)
- Primary 200: #C4D7E6 (Ice Blue - Subtle backgrounds)
- Primary 100: #E5EEF5 (Off White - Light mode backgrounds)
```

### Accent Colors

```
Verification Green (Success, Verified Evidence)
- Success 700: #0D4D3B (Dark Green)
- Success 600: #167D5A (Forest Green)
- Success 500: #22C55E (Bright Green) ← Primary success
- Success 400: #4ADE80 (Light Green)
- Success 300: #86EFAC (Pale Green)

Alert Red (Tampering, Errors, Urgent)
- Error 700: #7F1D1D (Dark Red)
- Error 600: #B91C1C (Crimson)
- Error 500: #EF4444 (Bright Red) ← Primary error
- Error 400: #F87171 (Light Red)
- Error 300: #FCA5A5 (Pale Red)

Warning Orange (Pending, Review Required)
- Warning 700: #7C2D12 (Dark Orange)
- Warning 600: #C2410C (Burnt Orange)
- Warning 500: #F97316 (Orange) ← Primary warning
- Warning 400: #FB923C (Light Orange)
- Warning 300: #FDBA74 (Pale Orange)

Blockchain Purple (Immutable, Cryptographic)
- Accent 700: #4C1D95 (Dark Purple)
- Accent 600: #6D28D9 (Royal Purple)
- Accent 500: #8B5CF6 (Bright Purple) ← Primary accent
- Accent 400: #A78BFA (Light Purple)
- Accent 300: #C4B5FD (Pale Purple)
```

### Neutral Grays

```
- Gray 900: #0F172A (Text - Primary)
- Gray 800: #1E293B (Text - Secondary)
- Gray 700: #334155 (Text - Tertiary)
- Gray 600: #475569 (Borders - Strong)
- Gray 500: #64748B (Borders - Medium)
- Gray 400: #94A3B8 (Borders - Light)
- Gray 300: #CBD5E1 (Disabled text)
- Gray 200: #E2E8F0 (Subtle backgrounds)
- Gray 100: #F1F5F9 (Backgrounds)
- Gray 50: #F8FAFC (White alternative)
```

### Semantic Colors

```
Info: #3B82F6 (Blue)
Blockchain Verified: #8B5CF6 (Purple with glow effect)
Evidence Sealed: #FBBF24 (Amber - sealed/locked)
Chain Active: #10B981 (Teal - active custody chain)
Evidence Archived: #6B7280 (Gray - closed cases)
```

### Usage Guidelines

**Backgrounds:**
- Dark Mode (Primary): Gray 900, Primary 900
- Cards/Panels: Primary 800, Primary 700
- Light Mode: Gray 50, Primary 100

**Text:**
- Primary: Gray 900 (light mode), Gray 100 (dark mode)
- Secondary: Gray 700 (light mode), Gray 400 (dark mode)
- Tertiary: Gray 500 (light mode), Gray 500 (dark mode)

**Interactive Elements:**
- Primary CTA: Accent 500 (purple)
- Secondary CTA: Primary 600
- Destructive: Error 500
- Success: Success 500

**Verification Badges:**
- Verified: Success 500 with green glow
- Pending: Warning 500 with orange pulse
- Tampered: Error 500 with red glow
- Sealed: Amber 500 with lock icon

---

## 3. Typography

### Font Families

**Primary Font: Inter**
- Usage: UI elements, body text, data displays
- Rationale: Excellent readability at small sizes, professional, widely supported
- Weights: 400 (Regular), 500 (Medium), 600 (Semibold), 700 (Bold)

**Monospace Font: JetBrains Mono**
- Usage: Hashes, evidence IDs, blockchain addresses, code
- Rationale: Clear differentiation of characters, technical aesthetic
- Weights: 400 (Regular), 500 (Medium)

**Display Font: Poppins**
- Usage: Large headings, marketing pages, onboarding
- Rationale: Modern, authoritative, strong presence
- Weights: 600 (Semibold), 700 (Bold)

### Type Scale

```
Display 1 (Hero Headlines)
- Font: Poppins Bold
- Size: 56px / 3.5rem
- Line Height: 64px / 1.14
- Letter Spacing: -0.02em
- Use: Landing page hero, major announcements

Display 2 (Section Headers)
- Font: Poppins Semibold
- Size: 48px / 3rem
- Line Height: 56px / 1.17
- Letter Spacing: -0.01em
- Use: Page titles, feature highlights

Heading 1
- Font: Inter Bold
- Size: 36px / 2.25rem
- Line Height: 44px / 1.22
- Letter Spacing: -0.01em
- Use: Dashboard titles, modal headers

Heading 2
- Font: Inter Semibold
- Size: 30px / 1.875rem
- Line Height: 38px / 1.27
- Letter Spacing: 0
- Use: Section titles, card headers

Heading 3
- Font: Inter Semibold
- Size: 24px / 1.5rem
- Line Height: 32px / 1.33
- Letter Spacing: 0
- Use: Subsection titles, panel headers

Heading 4
- Font: Inter Semibold
- Size: 20px / 1.25rem
- Line Height: 28px / 1.4
- Letter Spacing: 0
- Use: Card titles, list headers

Body Large
- Font: Inter Regular
- Size: 18px / 1.125rem
- Line Height: 28px / 1.56
- Letter Spacing: 0
- Use: Introduction paragraphs, key descriptions

Body Regular
- Font: Inter Regular
- Size: 16px / 1rem
- Line Height: 24px / 1.5
- Letter Spacing: 0
- Use: Default body text, form fields

Body Small
- Font: Inter Regular
- Size: 14px / 0.875rem
- Line Height: 20px / 1.43
- Letter Spacing: 0
- Use: Secondary text, captions, metadata

Caption
- Font: Inter Medium
- Size: 12px / 0.75rem
- Line Height: 16px / 1.33
- Letter Spacing: 0.01em
- Use: Labels, timestamps, hints

Overline
- Font: Inter Semibold
- Size: 12px / 0.75rem
- Line Height: 16px / 1.33
- Letter Spacing: 0.08em
- Text Transform: Uppercase
- Use: Category labels, status tags

Monospace Regular (Hashes/IDs)
- Font: JetBrains Mono Regular
- Size: 14px / 0.875rem
- Line Height: 20px / 1.43
- Letter Spacing: 0
- Use: Evidence IDs, blockchain hashes, CIDs
```

### Typography Usage Guidelines

**Evidence Data:**
- Evidence IDs: Monospace Regular, Primary color
- Hashes: Monospace Regular, Accent 400 (purple tint)
- Timestamps: Caption, Gray 600
- Case Numbers: Heading 4, Primary color

**Status Text:**
- Verified: Body Small, Success 600, Semibold
- Pending: Body Small, Warning 600, Semibold
- Tampered: Body Small, Error 600, Semibold

**Interactive Elements:**
- Buttons: Inter Semibold, 14-16px
- Links: Inter Medium, 14-16px, Accent 500
- Form Labels: Inter Medium, 14px

---

## 4. Layout Structure

### Grid System

**Desktop (1440px+)**
- 12-column grid
- Gutter: 24px
- Margin: 64px
- Max content width: 1312px

**Tablet (768px - 1439px)**
- 8-column grid
- Gutter: 20px
- Margin: 40px
- Max content width: 688px

**Mobile (320px - 767px)**
- 4-column grid
- Gutter: 16px
- Margin: 20px
- Full width: 100%

### Spacing System

Based on 8px baseline grid:

```
Spacing Scale:
- xs: 4px (0.25rem)
- sm: 8px (0.5rem)
- md: 16px (1rem)
- lg: 24px (1.5rem)
- xl: 32px (2rem)
- 2xl: 40px (2.5rem)
- 3xl: 48px (3rem)
- 4xl: 64px (4rem)
- 5xl: 80px (5rem)
- 6xl: 96px (6rem)

Component Spacing:
- Padding (Cards): 24px (lg)
- Padding (Buttons): 12px 24px (sm lg)
- Margin (Sections): 64px (4xl)
- Gap (Grids): 16px (md)
- Gap (Lists): 12px (sm)
```

### Layout Templates

**Dashboard Layout (3-Column)**
```
┌────────────────────────────────────────────────────┐
│ Header (Fixed, 64px height)                        │
├────┬──────────────────────────────────────────┬────┤
│    │                                          │    │
│ S  │        Main Content Area                 │ R  │
│ i  │        (Evidence cards, tables, etc)     │ i  │
│ d  │                                          │ g  │
│ e  │                                          │ h  │
│    │                                          │ t  │
│ N  │                                          │    │
│ a  │                                          │ S  │
│ v  │                                          │ i  │
│    │                                          │ d  │
│ 2  │                                          │ e  │
│ 4  │                                          │    │
│ 0  │                                          │ 3  │
│ p  │                                          │ 2  │
│ x  │                                          │ 0  │
│    │                                          │ p  │
│    │                                          │ x  │
└────┴──────────────────────────────────────────┴────┘
```

**Single Column Layout (Evidence Detail)**
```
┌────────────────────────────────────────────────────┐
│ Header (Fixed, 64px height)                        │
├────────────────────────────────────────────────────┤
│                                                    │
│  Breadcrumb Navigation                             │
│                                                    │
│  ┌──────────────────────────────────────────────┐ │
│  │ Evidence Header Card                         │ │
│  │ (ID, Type, Status, Actions)                  │ │
│  └──────────────────────────────────────────────┘ │
│                                                    │
│  ┌──────────────────────────────────────────────┐ │
│  │ File Preview / Metadata Panel                │ │
│  └──────────────────────────────────────────────┘ │
│                                                    │
│  ┌──────────────────────────────────────────────┐ │
│  │ Chain of Custody Timeline                    │ │
│  └──────────────────────────────────────────────┘ │
│                                                    │
│  ┌──────────────────────────────────────────────┐ │
│  │ Full Audit Trail (Table)                     │ │
│  └──────────────────────────────────────────────┘ │
│                                                    │
└────────────────────────────────────────────────────┘
```

**Modal Overlay Layout**
```
┌────────────────────────────────────────────────────┐
│                 Dimmed Background                  │
│                                                    │
│      ┌────────────────────────────────────┐       │
│      │ Modal Header           [X]         │       │
│      ├────────────────────────────────────┤       │
│      │                                    │       │
│      │  Modal Content                     │       │
│      │  (Form fields, info, etc)          │       │
│      │                                    │       │
│      │                                    │       │
│      ├────────────────────────────────────┤       │
│      │  [Cancel]  [Primary Action]        │       │
│      └────────────────────────────────────┘       │
│                                                    │
└────────────────────────────────────────────────────┘
```

---

## 5. Component Library

### 5.1 Buttons

**Primary Button**
```
Style:
- Background: Accent 500 (purple)
- Text: White, Inter Semibold 16px
- Padding: 12px 24px
- Border Radius: 8px
- Box Shadow: 0 2px 4px rgba(139, 92, 246, 0.2)
- Transition: all 0.2s ease

Hover State:
- Background: Accent 600
- Box Shadow: 0 4px 8px rgba(139, 92, 246, 0.3)
- Transform: translateY(-1px)

Active State:
- Background: Accent 700
- Transform: translateY(0)

Disabled State:
- Background: Gray 300
- Text: Gray 500
- Cursor: not-allowed
- Box Shadow: none
```

**Secondary Button**
```
Style:
- Background: Transparent
- Border: 2px solid Primary 600
- Text: Primary 600, Inter Semibold 16px
- Padding: 10px 22px (accounting for border)
- Border Radius: 8px

Hover State:
- Background: Primary 600
- Text: White
- Border: 2px solid Primary 600

Active State:
- Background: Primary 700
```

**Destructive Button**
```
Style:
- Background: Error 500
- Text: White, Inter Semibold 16px
- Padding: 12px 24px
- Border Radius: 8px
- Box Shadow: 0 2px 4px rgba(239, 68, 68, 0.2)

Hover State:
- Background: Error 600
- Box Shadow: 0 4px 8px rgba(239, 68, 68, 0.3)
```

**Icon Button**
```
Style:
- Size: 40px × 40px
- Background: Primary 700
- Icon: Gray 300, 20px
- Border Radius: 8px

Hover State:
- Background: Primary 600
- Icon: White
```

### 5.2 Form Elements

**Text Input**
```
Default State:
- Background: Primary 800
- Border: 1px solid Primary 600
- Text: Gray 100, Inter Regular 16px
- Padding: 12px 16px
- Border Radius: 8px
- Placeholder: Gray 500

Focus State:
- Border: 2px solid Accent 500
- Box Shadow: 0 0 0 3px rgba(139, 92, 246, 0.1)
- Outline: none

Error State:
- Border: 2px solid Error 500
- Box Shadow: 0 0 0 3px rgba(239, 68, 68, 0.1)

Disabled State:
- Background: Primary 900
- Border: 1px solid Gray 700
- Text: Gray 600
- Cursor: not-allowed
```

**Dropdown Select**
```
Style:
- Same as Text Input
- Right Icon: Chevron Down, 16px
- Dropdown Menu:
  - Background: Primary 700
  - Border: 1px solid Primary 600
  - Border Radius: 8px
  - Box Shadow: 0 8px 16px rgba(0, 0, 0, 0.3)
  - Max Height: 300px (scrollable)

Dropdown Item:
- Padding: 12px 16px
- Hover: Background Primary 600
- Selected: Background Accent 500
```

**Checkbox**
```
Unchecked:
- Size: 20px × 20px
- Border: 2px solid Primary 600
- Border Radius: 4px
- Background: Transparent

Checked:
- Background: Accent 500
- Border: 2px solid Accent 500
- Checkmark: White, bold

Indeterminate:
- Background: Accent 500
- Icon: Horizontal line (white)

Disabled:
- Border: 2px solid Gray 600
- Background: Gray 800
- Cursor: not-allowed
```

**Radio Button**
```
Unchecked:
- Size: 20px × 20px
- Border: 2px solid Primary 600
- Border Radius: 50%
- Background: Transparent

Checked:
- Border: 2px solid Accent 500
- Inner Circle: 10px, Background Accent 500

Disabled:
- Border: 2px solid Gray 600
- Background: Gray 800
```

**File Upload Zone**
```
Style:
- Border: 2px dashed Primary 600
- Border Radius: 12px
- Background: Primary 800
- Padding: 40px
- Text Align: Center
- Icon: Upload cloud, 48px, Accent 400

Hover State:
- Border: 2px dashed Accent 500
- Background: Primary 700

Active Upload:
- Border: 2px solid Accent 500
- Background: Accent 500 (10% opacity)
- Progress Bar: Accent 500
```

### 5.3 Cards

**Evidence Card**
```
Style:
- Background: Primary 700
- Border: 1px solid Primary 600
- Border Radius: 12px
- Padding: 24px
- Box Shadow: 0 4px 8px rgba(0, 0, 0, 0.2)

Hover State:
- Border: 1px solid Accent 500
- Box Shadow: 0 8px 16px rgba(0, 0, 0, 0.3)
- Transform: translateY(-2px)
- Transition: all 0.2s ease

Structure:
┌────────────────────────────────────┐
│ [Icon]  Evidence #12345            │
│         Physical Evidence          │
│                                    │
│ Status: ● Verified                 │
│ Custodian: Officer J. Smith        │
│ Last Updated: 2 hours ago          │
│                                    │
│ [View Details →]                   │
└────────────────────────────────────┘
```

**Stat Card (Dashboard)**
```
Style:
- Background: Gradient (Primary 800 → Primary 700)
- Border: 1px solid Primary 600
- Border Radius: 16px
- Padding: 32px
- Box Shadow: 0 4px 12px rgba(0, 0, 0, 0.25)

Structure:
┌────────────────────────────────────┐
│ Total Evidence Items               │
│                                    │
│        2,847                       │
│                                    │
│ ↑ 12% from last month              │
└────────────────────────────────────┘
```

**Alert Card**
```
Info Alert:
- Background: rgba(59, 130, 246, 0.1)
- Border-Left: 4px solid Info Blue
- Icon: Info Circle (blue)

Success Alert:
- Background: rgba(34, 197, 94, 0.1)
- Border-Left: 4px solid Success 500
- Icon: Check Circle (green)

Warning Alert:
- Background: rgba(249, 115, 22, 0.1)
- Border-Left: 4px solid Warning 500
- Icon: Alert Triangle (orange)

Error Alert:
- Background: rgba(239, 68, 68, 0.1)
- Border-Left: 4px solid Error 500
- Icon: Alert Octagon (red)
```

### 5.4 Badges & Tags

**Status Badge**
```
Verified:
- Background: Success 500
- Text: White, Inter Semibold 12px
- Padding: 4px 12px
- Border Radius: 16px (pill shape)
- Icon: Check, 12px (left)
- Glow Effect: 0 0 8px rgba(34, 197, 94, 0.4)

Pending:
- Background: Warning 500
- Text: White
- Icon: Clock, 12px
- Pulse Animation: subtle opacity 0.7 → 1.0

Tampered:
- Background: Error 500
- Text: White
- Icon: Alert Triangle, 12px
- Glow Effect: 0 0 8px rgba(239, 68, 68, 0.4)

Sealed:
- Background: Amber 500
- Text: Gray 900
- Icon: Lock, 12px
```

**Role Tag**
```
Style:
- Background: Primary 600
- Text: Gray 200, Inter Medium 12px
- Padding: 4px 10px
- Border Radius: 6px
- Border: 1px solid Primary 500

Colors by Role:
- Officer: Blue (Primary 600)
- Custodian: Teal
- Analyst: Purple (Accent 600)
- Prosecutor: Orange (Warning 600)
- Auditor: Gray (Gray 600)
```

**Evidence Type Tag**
```
Style:
- Background: Transparent
- Border: 1px solid Gray 600
- Text: Gray 400, Inter Medium 12px
- Padding: 4px 10px
- Border Radius: 6px
- Icon: 14px (left)

Types:
- Physical: Package icon
- Image: Camera icon
- Video: Film icon
- Audio: Microphone icon
- Document: File icon
```

### 5.5 Navigation Components

**Top Navigation Bar**
```
Style:
- Height: 64px
- Background: Primary 900
- Border Bottom: 1px solid Primary 700
- Position: Fixed, z-index: 1000
- Box Shadow: 0 2px 8px rgba(0, 0, 0, 0.3)

Structure:
┌──────────────────────────────────────────────────┐
│ [Logo] Evidence Manager    [Search]  [User Menu] │
└──────────────────────────────────────────────────┘

Elements:
- Logo: 40px height, left aligned
- Search Bar: 400px width, center
- User Menu: Avatar (32px), dropdown
```

**Side Navigation**
```
Style:
- Width: 240px
- Background: Primary 900
- Border Right: 1px solid Primary 700
- Padding: 24px 16px

Nav Item (Default):
- Padding: 12px 16px
- Border Radius: 8px
- Text: Gray 400, Inter Medium 14px
- Icon: 20px (left), Gray 400

Nav Item (Active):
- Background: Accent 500 (10% opacity)
- Text: Accent 400
- Icon: Accent 400
- Border Left: 3px solid Accent 500

Nav Item (Hover):
- Background: Primary 700
- Text: Gray 200
- Icon: Gray 200
```

**Breadcrumbs**
```
Style:
- Text: Gray 500, Inter Regular 14px
- Separator: "/" or Chevron Right icon
- Padding: 16px 0

Active Crumb:
- Text: Gray 200, Inter Medium 14px
- No hover effect

Crumb Hover:
- Text: Accent 400
- Cursor: pointer
```

**Tabs**
```
Style:
- Border Bottom: 2px solid Primary 700
- Padding: 0

Tab (Inactive):
- Padding: 12px 24px
- Text: Gray 500, Inter Medium 14px
- Border Bottom: 2px solid transparent

Tab (Active):
- Text: Accent 400, Inter Semibold 14px
- Border Bottom: 2px solid Accent 500

Tab (Hover):
- Text: Gray 300
- Background: Primary 800 (subtle)
```

### 5.6 Data Display Components

**Table**
```
Style:
- Background: Primary 800
- Border: 1px solid Primary 600
- Border Radius: 12px
- Overflow: hidden

Table Header:
- Background: Primary 700
- Text: Gray 300, Inter Semibold 12px, Uppercase
- Padding: 16px
- Border Bottom: 2px solid Primary 600

Table Row:
- Padding: 16px
- Border Bottom: 1px solid Primary 700
- Text: Gray 200, Inter Regular 14px

Table Row (Hover):
- Background: Primary 700
- Cursor: pointer

Table Row (Selected):
- Background: Accent 500 (5% opacity)
- Border Left: 3px solid Accent 500

Sortable Column Header:
- Icon: Arrow Up/Down, 16px (right)
- Hover: Text Accent 400, cursor pointer
```

**Timeline (Chain of Custody)**
```
Style:
- Vertical line: 2px solid Primary 600
- Node: 12px circle, Background Accent 500
- Connector: Dashed line between nodes

Timeline Event:
┌────────────────────────────────────┐
│ ● Jan 15, 2026 10:30 AM            │
│ │                                  │
│ │ Evidence Collected               │
│ │ Officer: J. Smith (#5423)        │
│ │ Location: Crime Scene Alpha      │
│ │ Signature: 0x8a3b...             │
│ │                                  │
│ ⋮                                  │
└────────────────────────────────────┘

Node States:
- Completed: Accent 500, solid circle
- Current: Accent 500, pulsing ring
- Future: Gray 600, outline circle
- Error: Error 500, solid circle with alert icon
```

**Hash Display Block**
```
Style:
- Background: Primary 900
- Border: 1px solid Primary 600
- Border Radius: 8px
- Padding: 16px
- Font: JetBrains Mono Regular 14px
- Text: Accent 400
- Icon: Copy button (right), 16px

Hover State:
- Border: 1px solid Accent 500
- Copy button visible

Copied State:
- Copy button: Check icon, Success 500
- Brief success message
```

**Progress Bar**
```
Track:
- Height: 8px
- Background: Primary 700
- Border Radius: 4px

Fill:
- Background: Accent 500
- Border Radius: 4px
- Animation: Smooth transition 0.3s

With Percentage:
- Text: Gray 400, Inter Medium 12px
- Position: Right of bar or centered inside
```

### 5.7 Modal & Overlay Components

**Modal Dialog**
```
Overlay:
- Background: rgba(0, 0, 0, 0.7)
- Backdrop Blur: 4px
- Z-index: 2000

Modal Container:
- Background: Primary 800
- Border: 1px solid Primary 600
- Border Radius: 16px
- Box Shadow: 0 16px 32px rgba(0, 0, 0, 0.5)
- Max Width: 600px
- Padding: 0

Modal Header:
- Background: Primary 700
- Padding: 24px
- Border Bottom: 1px solid Primary 600
- Title: Heading 3
- Close Button: Top right, 40px × 40px

Modal Body:
- Padding: 24px
- Max Height: 60vh
- Overflow: auto

Modal Footer:
- Padding: 24px
- Border Top: 1px solid Primary 600
- Buttons: Right aligned, 16px gap
```

**Tooltip**
```
Style:
- Background: Gray 900
- Text: Gray 100, Inter Regular 12px
- Padding: 8px 12px
- Border Radius: 6px
- Box Shadow: 0 4px 8px rgba(0, 0, 0, 0.3)
- Arrow: 6px triangle pointing to trigger
- Max Width: 200px

Animation:
- Fade in: 0.15s
- Position: Auto (top, bottom, left, right)
```

**Dropdown Menu**
```
Style:
- Background: Primary 700
- Border: 1px solid Primary 600
- Border Radius: 8px
- Box Shadow: 0 8px 16px rgba(0, 0, 0, 0.3)
- Padding: 8px

Menu Item:
- Padding: 10px 16px
- Border Radius: 6px
- Text: Gray 200, Inter Regular 14px
- Icon: 18px (left), optional

Menu Item (Hover):
- Background: Primary 600
- Text: White

Menu Item (Destructive):
- Text: Error 400
- Icon: Error 400

Menu Divider:
- Height: 1px
- Background: Primary 600
- Margin: 8px 0
```

### 5.8 Special Components

**Verification Badge (Large)**
```
Style:
- Size: 80px × 80px
- Border: 3px solid Success 500
- Border Radius: 50%
- Background: Gradient (Success 700 → Success 500)
- Box Shadow: 0 0 24px rgba(34, 197, 94, 0.6)
- Icon: Check, 40px, White
- Animation: Pulse glow effect

States:
- Verified: Green glow, check icon
- Pending: Orange glow, clock icon, pulse
- Tampered: Red glow, X icon, shake animation
```

**Blockchain Connection Indicator**
```
Style:
- Small pill (4px × 4px dot + text)
- Position: Top right corner or nav bar

Connected:
- Dot: Success 500
- Text: "Blockchain Active"
- Glow: 0 0 8px rgba(34, 197, 94, 0.6)
- Pulse animation

Disconnected:
- Dot: Error 500
- Text: "Connection Lost"
- No animation
```

**Evidence Preview Card**
```
Image Evidence:
┌────────────────────────────────┐
│                                │
│     [Image Thumbnail]          │
│                                │
├────────────────────────────────┤
│ evidence_img_001.jpg           │
│ 2.4 MB • 1920×1080             │
│ Hash: 0x7e4a...verified ✓      │
└────────────────────────────────┘

Document Evidence:
┌────────────────────────────────┐
│  [File Icon]                   │
│                                │
│  forensic_report.pdf           │
│  845 KB • 12 pages             │
│  Hash: 0x3f2b...verified ✓     │
│                                │
│  [Download] [Verify]           │
└────────────────────────────────┘
```

---

## 6. User Flows

### 6.1 Authentication Flow

```
User Journey: Sign In

[Landing Page] 
    ↓
[Sign In Page]
    ↓
Enter credentials (email + password)
    ↓
Two-Factor Authentication (2FA)
    ↓
Verify code from authenticator app
    ↓
[Dashboard - Role-specific view]

Screen Progression:
1. Landing: Hero section with "Sign In" CTA
2. Sign In: Email/password form + "Forgot Password" link
3. 2FA: 6-digit code input + "Resend Code" option
4. Dashboard: Welcome message + quick stats
```

**Sign In Page Design:**
```
┌────────────────────────────────────────────────────┐
│                                                    │
│              [Logo] Evidence Manager               │
│                                                    │
│    ┌──────────────────────────────────────────┐   │
│    │                                          │   │
│    │  Sign In to Your Account                 │   │
│    │                                          │   │
│    │  Email                                   │   │
│    │  [________________________]              │   │
│    │                                          │   │
│    │  Password                                │   │
│    │  [________________________] [👁]         │   │
│    │                                          │   │
│    │  [ ] Remember me    Forgot password?    │   │
│    │                                          │   │
│    │  [       Sign In       ]                 │   │
│    │                                          │   │
│    │  ────────── or ──────────                │   │
│    │                                          │   │
│    │  [   Sign in with SSO   ]                │   │
│    │                                          │   │
│    └──────────────────────────────────────────┘   │
│                                                    │
│         Secure access via Hyperledger Fabric      │
│                                                    │
└────────────────────────────────────────────────────┘
```

### 6.2 Evidence Registration Flow

```
User Journey: Register New Evidence

[Dashboard]
    ↓
Click "Register Evidence" button
    ↓
[Evidence Registration Form]
    ↓
Fill case details (Case ID, description, location)
    ↓
Upload digital file (photo, video, document)
    ↓
System generates hash automatically
    ↓
Review summary + metadata
    ↓
Submit to blockchain
    ↓
[Confirmation Screen]
    ↓
View Evidence Detail or Return to Dashboard

Steps with UI:
1. Dashboard → Primary CTA button in top right
2. Form Page → Multi-step form with progress indicator
3. File Upload → Drag-and-drop zone with preview
4. Review → Summary card with all data
5. Confirmation → Success message + Evidence ID + hash
```

**Evidence Registration Form:**
```
┌────────────────────────────────────────────────────┐
│ ← Back to Dashboard                [Save Draft] [X]│
├────────────────────────────────────────────────────┤
│                                                    │
│  Register New Evidence                             │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━                         │
│  Step 1 of 3: Case Information                     │
│                                                    │
│  Case ID *                                         │
│  [________________________]                        │
│                                                    │
│  Evidence Type *                                   │
│  [ Select type ▼ ]                                 │
│                                                    │
│  Description *                                     │
│  [________________________________________]        │
│  [________________________________________]        │
│                                                    │
│  Location (GPS)                                    │
│  [📍 Use current location] [_____________]         │
│                                                    │
│  Tags (optional)                                   │
│  [________________________]                        │
│  + Add tag                                         │
│                                                    │
│                         [Cancel] [Next: Upload →] │
│                                                    │
└────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────┐
│                                                    │
│  Step 2 of 3: Upload Digital Files                │
│                                                    │
│  ┌──────────────────────────────────────────────┐ │
│  │          ☁️                                   │ │
│  │                                              │ │
│  │   Drag and drop files here                   │ │
│  │   or click to browse                         │ │
│  │                                              │ │
│  │   Supported: JPG, PNG, MP4, PDF, DOCX        │ │
│  │   Max size: 5GB per file                     │ │
│  └──────────────────────────────────────────────┘ │
│                                                    │
│  Uploaded Files:                                   │
│  ┌──────────────────────────────────────────────┐ │
│  │ 📷 crime_scene_01.jpg  [✓ Hash generated]   │ │
│  │    2.4 MB • Hash: 0x7e4a...                  │ │
│  │    [Remove]                                  │ │
│  └──────────────────────────────────────────────┘ │
│                                                    │
│                     [← Back] [Next: Review →]     │
│                                                    │
└────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────┐
│                                                    │
│  Step 3 of 3: Review & Submit                      │
│                                                    │
│  Evidence Summary                                  │
│  ┌──────────────────────────────────────────────┐ │
│  │ Case ID: #2026-001-ALpha                     │ │
│  │ Type: Physical Evidence                      │ │
│  │ Description: Weapon found at scene           │ │
│  │ Location: 40.7128° N, 74.0060° W             │ │
│  │ Tags: weapon, firearm, evidence-room-1       │ │
│  │                                              │ │
│  │ Attached Files: 1                            │ │
│  │ • crime_scene_01.jpg (2.4 MB)                │ │
│  │   Hash: 0x7e4a3c2b8f91d...                   │ │
│  │                                              │ │
│  │ Officer: J. Smith (#5423)                    │ │
│  │ Timestamp: Jan 15, 2026 10:30 AM             │ │
│  └──────────────────────────────────────────────┘ │
│                                                    │
│  ⚠️ Once submitted, this record will be immutably │
│     stored on the blockchain.                     │
│                                                    │
│                   [← Back] [Submit to Blockchain] │
│                                                    │
└────────────────────────────────────────────────────┘
```

### 6.3 Chain of Custody Transfer Flow

```
User Journey: Transfer Evidence Custody

[Dashboard] or [Evidence Detail Page]
    ↓
Click "Transfer Custody" button
    ↓
[Transfer Modal]
    ↓
Select recipient (custodian, analyst, etc.)
    ↓
Enter reason for transfer
    ↓
Digitally sign transfer request
    ↓
Submit to blockchain
    ↓
[Pending Status]
    ↓
Recipient receives notification
    ↓
Recipient reviews and approves
    ↓
Recipient digitally signs acceptance
    ↓
[Transfer Complete]
    ↓
Both parties receive confirmation
```

**Transfer Modal:**
```
┌────────────────────────────────────────────────────┐
│ Transfer Evidence Custody                      [X] │
├────────────────────────────────────────────────────┤
│                                                    │
│  Evidence: #12345 - Weapon evidence                │
│  Current Custodian: Officer J. Smith              │
│                                                    │
│  Transfer To *                                     │
│  [ Select recipient ▼ ]                            │
│  └─ Forensic Lab - Analyst M. Johnson              │
│     Evidence Room - Custodian K. Lee               │
│     Prosecutor's Office - Attorney R. Davis        │
│                                                    │
│  Reason for Transfer *                             │
│  [________________________________________]        │
│  [________________________________________]        │
│                                                    │
│  Expected Return Date (optional)                   │
│  [__________] 📅                                   │
│                                                    │
│  Additional Notes                                  │
│  [________________________________________]        │
│                                                    │
│  ☑ I confirm this transfer is authorized           │
│                                                    │
│  Digital Signature:                                │
│  [Your signature will be cryptographically signed] │
│  Sign with: Badge #5423                            │
│                                                    │
│                           [Cancel] [Request Transfer]│
│                                                    │
└────────────────────────────────────────────────────┘
```

### 6.4 Evidence Verification Flow

```
User Journey: Verify Evidence Integrity

[Evidence Detail Page]
    ↓
Click "Verify Integrity" button
    ↓
System retrieves file from IPFS
    ↓
System calculates current SHA-256 hash
    ↓
System compares with blockchain-stored hash
    ↓
[Verification Result]
    ↓
Display: VERIFIED ✓ or TAMPERED ⚠️
    ↓
Show detailed hash comparison
    ↓
Log verification event on blockchain
```

**Verification Result Screen:**
```
┌────────────────────────────────────────────────────┐
│                                                    │
│            ✓ EVIDENCE VERIFIED                     │
│                                                    │
│  Evidence: #12345 - crime_scene_01.jpg             │
│                                                    │
│  ┌──────────────────────────────────────────────┐ │
│  │                                              │ │
│  │  Verification Status: PASSED                 │ │
│  │                                              │ │
│  │  Original Hash (Blockchain):                 │ │
│  │  0x7e4a3c2b8f91d5e6a7b8c9d0e1f2g3h4i5j6k7l8  │ │
│  │                                              │ │
│  │  Current Hash (Calculated):                  │ │
│  │  0x7e4a3c2b8f91d5e6a7b8c9d0e1f2g3h4i5j6k7l8  │ │
│  │                                              │ │
│  │  ✓ Hashes Match - File Integrity Confirmed   │ │
│  │                                              │ │
│  │  Verified On: Jan 15, 2026 2:45 PM           │ │
│  │  Verified By: Officer J. Smith (#5423)       │ │
│  │                                              │ │
│  │  Blockchain Transaction:                     │ │
│  │  0x8b5c...9d3e                                │ │
│  │  [View on Explorer →]                        │ │
│  │                                              │ │
│  └──────────────────────────────────────────────┘ │
│                                                    │
│  [Download Verification Report] [Close]            │
│                                                    │
└────────────────────────────────────────────────────┘
```

### 6.5 Audit Trail Review Flow

```
User Journey: Review Evidence History

[Evidence Detail Page]
    ↓
Scroll to "Chain of Custody" section
    ↓
View timeline visualization
    ↓
Click on specific event for details
    ↓
[Event Detail Modal]
    ↓
Review: timestamp, user, action, signatures
    ↓
Export audit trail for court
```

---

## 7. Screen Designs

### 7.1 Landing Page

**Hero Section:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│  [Logo] Evidence Manager         [Features] [About] [Sign In]│
│                                                            │
│  ┌────────────────────────────────────────────────────┐   │
│  │                                                    │   │
│  │  Secure Criminal Evidence Management               │   │
│  │  Built on Blockchain                               │   │
│  │                                                    │   │
│  │  Immutable • Transparent • Legally Defensible      │   │
│  │                                                    │   │
│  │  [Request Demo]  [Learn More]                      │   │
│  │                                                    │   │
│  │                   [3D Blockchain Visualization →]  │   │
│  │                   (Animated purple/blue nodes      │   │
│  │                    connecting in network pattern)  │   │
│  │                                                    │   │
│  └────────────────────────────────────────────────────┘   │
│                                                            │
│  Trusted by 50+ Law Enforcement Agencies                   │
│  [Agency Logo] [Agency Logo] [Agency Logo]                 │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**Features Section:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│          Why Choose Blockchain Evidence Manager?           │
│                                                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │   [Icon]     │  │   [Icon]     │  │   [Icon]     │    │
│  │              │  │              │  │              │    │
│  │ Immutable    │  │ Transparent  │  │   Secure     │    │
│  │ Records      │  │ Audit Trails │  │   Storage    │    │
│  │              │  │              │  │              │    │
│  │ Tamper-proof │  │ Every action │  │ Encrypted,   │    │
│  │ blockchain   │  │ logged with  │  │ decentralized│    │
│  │ ensures data │  │ cryptographic│  │ IPFS storage │    │
│  │ integrity    │  │ proof        │  │ for files    │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│                                                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │   [Icon]     │  │   [Icon]     │  │   [Icon]     │    │
│  │              │  │              │  │              │    │
│  │ Role-Based   │  │ Automated    │  │  Legal       │    │
│  │ Access       │  │ Workflows    │  │  Compliance  │    │
│  │              │  │              │  │              │    │
│  │ Granular     │  │ Smart        │  │ Meets FRE    │    │
│  │ permissions  │  │ contracts    │  │ 901-902      │    │
│  │ by user role │  │ streamline   │  │ standards    │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**How It Works Section:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│                 How It Works                               │
│                                                            │
│  ① Collect Evidence  →  ② Upload & Hash  →  ③ Blockchain  │
│                                              Recording     │
│     ↓                                                      │
│  ⑥ Court Verification  ←  ⑤ Analysis  ←  ④ Custody Chain  │
│                                                            │
│  [Interactive Diagram with Animated Flow]                  │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**Testimonials Section:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│           What Law Enforcement Professionals Say           │
│                                                            │
│  ┌──────────────────────────────────────────────────┐     │
│  │                                                  │     │
│  │  "The blockchain-based chain of custody has      │     │
│  │   eliminated evidence tampering concerns and     │     │
│  │   improved our case success rate by 40%."        │     │
│  │                                                  │     │
│  │  — Chief M. Rodriguez, Metro PD                  │     │
│  │                                                  │     │
│  └──────────────────────────────────────────────────┘     │
│                                                            │
│  [← Previous]  ● ○ ○  [Next →]                             │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**CTA Section:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│  Ready to Modernize Your Evidence Management?              │
│                                                            │
│  Schedule a demo with our team to see how blockchain       │
│  can transform your investigations.                        │
│                                                            │
│  [Schedule Demo]  [Contact Sales]                          │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

### 7.2 Dashboard (Officer View)

```
┌────────────────────────────────────────────────────────────┐
│ [Logo] Evidence Manager        [Search...]  [@] J. Smith   │
├────┬──────────────────────────────────────────────────┬────┤
│    │                                                  │    │
│ D  │  Welcome back, Officer Smith                     │ N  │
│ a  │  Tuesday, February 10, 2026                      │ o  │
│ s  │                                                  │ t  │
│ h  │  Quick Stats                                     │ i  │
│ b  │  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐            │ f  │
│ o  │  │  47  │ │   8  │ │  12  │ │   3  │            │ i  │
│ a  │  │Active│ │Pending│ │Verified│ │Alerts│           │ c  │
│ r  │  │Cases │ │Transfers│ │Today │ │      │           │ a  │
│ d  │  └──────┘ └──────┘ └──────┘ └──────┘            │ t  │
│    │                                                  │ i  │
│ C  │  My Recent Evidence                              │ o  │
│ a  │  ┌────────────────────────────────────────────┐ │ n  │
│ s  │  │ #12345  Weapon evidence  ● Verified        │ │ s  │
│ e  │  │ Case: 2026-001  |  2 hours ago             │ │    │
│ s  │  │ [View Details →]                           │ │ •  │
│    │  └────────────────────────────────────────────┘ │ P  │
│ E  │                                                  │ e  │
│ v  │  ┌────────────────────────────────────────────┐ │ n  │
│ i  │  │ #12344  CCTV footage  ⏱ Pending Transfer   │ │ d  │
│ d  │  │ Case: 2026-001  |  5 hours ago             │ │ i  │
│ e  │  │ [View Details →]                           │ │ n  │
│ n  │  └────────────────────────────────────────────┘ │ g  │
│ c  │                                                  │    │
│ e  │  ┌────────────────────────────────────────────┐ │ T  │
│    │  │ #12343  Forensic report  ● Verified        │ │ r  │
│ S  │  │ Case: 2025-089  |  1 day ago               │ │ a  │
│ e  │  │ [View Details →]                           │ │ n  │
│ a  │  └────────────────────────────────────────────┘ │ s  │
│ r  │                                                  │ f  │
│ c  │  [View All Evidence →]                           │ e  │
│ h  │                                                  │ r  │
│    │  Active Cases                                    │ s  │
│ P  │  ┌────────────────────────────────────────────┐ │    │
│ r  │  │ Case #2026-001 - Robbery Investigation     │ │ •  │
│ o  │  │ Evidence: 8 items  |  Last updated: 2h ago │ │ C  │
│ f  │  │ [Open Case →]                              │ │ u  │
│ i  │  └────────────────────────────────────────────┘ │ s  │
│ l  │                                                  │ t  │
│ e  │                        [+ Register Evidence]    │ o  │
│    │                                                  │ d  │
│    │                                                  │ y  │
│    │                                                  │    │
│    │                                                  │ R  │
│    │                                                  │ e  │
│    │                                                  │ q  │
│    │                                                  │ s  │
└────┴──────────────────────────────────────────────────┴────┘
```

### 7.3 Evidence Detail Page

```
┌────────────────────────────────────────────────────────────┐
│ [Logo] Evidence Manager        [Search...]  [@] J. Smith   │
├────┬──────────────────────────────────────────────────────┤
│    │                                                      │
│ S  │  Home / Evidence / #12345                            │
│ i  │                                                      │
│ d  │  ┌─────────────────────────────────────────────────┐│
│ e  │  │ Evidence #12345                    [Actions ▼]  ││
│    │  │ Physical Evidence - Weapon                      ││
│ N  │  │                                                 ││
│ a  │  │ Status: ● VERIFIED                              ││
│ v  │  │ Case: #2026-001-Alpha                           ││
│    │  │ Custodian: Officer J. Smith (#5423)             ││
│    │  │ Last Updated: 2 hours ago                       ││
│    │  │                                                 ││
│    │  │ [Transfer Custody] [Verify Integrity] [Export]  ││
│    │  └─────────────────────────────────────────────────┘│
│    │                                                      │
│    │  ┌─────────────────────────────────────────────────┐│
│    │  │ Evidence Details                                ││
│    │  │                                                 ││
│    │  │ ┌───────────────┐   Description:               ││
│    │  │ │               │   Weapon found at scene.     ││
│    │  │ │  [Evidence    │   Firearm (9mm handgun)      ││
│    │  │ │   Photo       │                              ││
│    │  │ │   Preview]    │   Collection Location:       ││
│    │  │ │               │   40.7128° N, 74.0060° W     ││
│    │  │ └───────────────┘                              ││
│    │  │                     Collection Date:            ││
│    │  │ Files Attached: 1   Jan 15, 2026 10:30 AM      ││
│    │  │                                                 ││
│    │  │ 📷 crime_scene_01.jpg                           ││
│    │  │    2.4 MB • 1920×1080                           ││
│    │  │    Hash: 0x7e4a3c2b8f91d... ✓ Verified         ││
│    │  │    [Download] [Verify Hash]                     ││
│    │  │                                                 ││
│    │  │ Tags: weapon, firearm, evidence-room-1          ││
│    │  └─────────────────────────────────────────────────┘│
│    │                                                      │
│    │  ┌─────────────────────────────────────────────────┐│
│    │  │ Chain of Custody Timeline                       ││
│    │  │                                                 ││
│    │  │ ●─── Jan 15, 2026 10:30 AM                      ││
│    │  │ │    Evidence Collected                         ││
│    │  │ │    Officer: J. Smith (#5423)                  ││
│    │  │ │    Location: Crime Scene Alpha                ││
│    │  │ │    Signature: 0x8a3b...                       ││
│    │  │ │                                               ││
│    │  │ ●─── Jan 15, 2026 11:15 AM                      ││
│    │  │ │    Transferred to Evidence Room               ││
│    │  │ │    From: J. Smith  →  To: K. Lee              ││
│    │  │ │    Reason: Secure storage                     ││
│    │  │ │                                               ││
│    │  │ ●─── Jan 15, 2026 2:00 PM                       ││
│    │  │ │    Transferred to Forensics Lab               ││
│    │  │ │    From: K. Lee  →  To: M. Johnson            ││
│    │  │ │    Reason: Analysis request                   ││
│    │  │ │                                               ││
│    │  │ ⊙─── Current Location                           ││
│    │  │      Forensics Lab                              ││
│    │  │      Custodian: Analyst M. Johnson              ││
│    │  │                                                 ││
│    │  └─────────────────────────────────────────────────┘│
│    │                                                      │
│    │  ┌─────────────────────────────────────────────────┐│
│    │  │ Full Audit Trail                                ││
│    │  │                                                 ││
│    │  │ Date/Time        Action        User      Hash   ││
│    │  │ ────────────────────────────────────────────────││
│    │  │ Jan 15 10:30 AM  Collected    J. Smith  0x8a3b..││
│    │  │ Jan 15 11:15 AM  Transferred  K. Lee    0x7c2d..││
│    │  │ Jan 15 2:00 PM   Transferred  M. Johnson 0x5b1a││
│    │  │ Jan 15 2:45 PM   Verified     J. Smith  0x9d4e..││
│    │  │                                                 ││
│    │  │ [Export Full Report] [View on Blockchain]       ││
│    │  └─────────────────────────────────────────────────┘│
│    │                                                      │
└────┴──────────────────────────────────────────────────────┘
```

### 7.4 Search & Filter Page

```
┌────────────────────────────────────────────────────────────┐
│ [Logo] Evidence Manager        [Search...]  [@] J. Smith   │
├────┬──────────────────────────────────────────────────────┤
│    │                                                      │
│ F  │  Evidence Search                                     │
│ i  │                                                      │
│ l  │  ┌──────────────────────────────────────────┐       │
│ t  │  │ [🔍] Search by ID, case, description...  │       │
│ e  │  └──────────────────────────────────────────┘       │
│ r  │                                                      │
│ s  │  Filters: [Evidence Type ▼] [Status ▼] [Date ▼]     │
│    │           Active Filters: Physical Evidence (×)      │
│    │                                                      │
│ ┌  │  Results: 23 evidence items                          │
│ │  │                                                      │
│ E  │  Sort by: [Most Recent ▼]   [Grid View] [List View] │
│ v  │                                                      │
│ i  │  ┌──────────────────────────────────────────────────┐│
│ d  │  │ #12345  |  Weapon evidence  |  ● Verified        ││
│ e  │  │ Case: 2026-001  |  Officer J. Smith              ││
│ n  │  │ Last Updated: 2 hours ago                        ││
│ c  │  │ [View Details →]                                 ││
│ e  │  └──────────────────────────────────────────────────┘│
│    │                                                      │
│ T  │  ┌──────────────────────────────────────────────────┐│
│ y  │  │ #12344  |  CCTV footage  |  ⏱ Pending Transfer   ││
│ p  │  │ Case: 2026-001  |  Officer J. Smith              ││
│ e  │  │ Last Updated: 5 hours ago                        ││
│    │  │ [View Details →]                                 ││
│    │  └──────────────────────────────────────────────────┘│
│ □  │                                                      │
│ P  │  ┌──────────────────────────────────────────────────┐│
│ h  │  │ #12343  |  Forensic report  |  ● Verified        ││
│ y  │  │ Case: 2025-089  |  Analyst M. Johnson            ││
│ s  │  │ Last Updated: 1 day ago                          ││
│ i  │  │ [View Details →]                                 ││
│ c  │  └──────────────────────────────────────────────────┘│
│ a  │                                                      │
│ l  │  ┌──────────────────────────────────────────────────┐│
│    │  │ #12342  |  Blood sample  |  ● Verified           ││
│ □  │  │ Case: 2026-001  |  Analyst M. Johnson            ││
│ I  │  │ Last Updated: 1 day ago                          ││
│ m  │  │ [View Details →]                                 ││
│ a  │  └──────────────────────────────────────────────────┘│
│ g  │                                                      │
│ e  │  [1] 2 3 4 ... 6  [Next →]                           │
│    │                                                      │
│ □  │                                                      │
│ V  │                                                      │
│ i  │                                                      │
│ d  │                                                      │
│ e  │                                                      │
│ o  │                                                      │
│    │                                                      │
│ S  │                                                      │
│ t  │                                                      │
│ a  │                                                      │
│ t  │                                                      │
│ u  │                                                      │
│ s  │                                                      │
│    │                                                      │
│ □  │                                                      │
│ A  │                                                      │
│ l  │                                                      │
│ l  │                                                      │
│    │                                                      │
│ ☑  │                                                      │
│ V  │                                                      │
│ e  │                                                      │
│ r  │                                                      │
│ i  │                                                      │
│ f  │                                                      │
│ i  │                                                      │
│ e  │                                                      │
│ d  │                                                      │
└────┴──────────────────────────────────────────────────────┘
```

### 7.5 Onboarding Flow

**Welcome Screen:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│                [Logo] Evidence Manager                     │
│                                                            │
│              Welcome to the Future of                      │
│              Evidence Management                           │
│                                                            │
│     Your evidence, secured by blockchain technology.       │
│                                                            │
│                                                            │
│              [Get Started]  [Watch Video]                  │
│                                                            │
│                                                            │
│              ━━━━━━━━━━━━━━━                               │
│              Progress: 1 of 4                              │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**Step 1: Role Selection:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│              Select Your Role                              │
│                                                            │
│   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│   │   [Icon]     │  │   [Icon]     │  │   [Icon]     │   │
│   │              │  │              │  │              │   │
│   │  Police      │  │  Evidence    │  │  Forensic    │   │
│   │  Officer     │  │  Custodian   │  │  Analyst     │   │
│   │              │  │              │  │              │   │
│   │  Collect &   │  │  Manage      │  │  Analyze &   │   │
│   │  register    │  │  custody     │  │  report      │   │
│   └──────────────┘  └──────────────┘  └──────────────┘   │
│                                                            │
│   ┌──────────────┐  ┌──────────────┐                      │
│   │   [Icon]     │  │   [Icon]     │                      │
│   │              │  │              │                      │
│   │  Prosecutor  │  │  Auditor/    │                      │
│   │              │  │  Supervisor  │                      │
│   │              │  │              │                      │
│   │  Review for  │  │  Monitor &   │                      │
│   │  court       │  │  audit       │                      │
│   └──────────────┘  └──────────────┘                      │
│                                                            │
│                          [Skip] [Next →]                   │
│                                                            │
│              ━━━━━━━━━━━━━━━                               │
│              Progress: 2 of 4                              │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**Step 2: Key Features Tour:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│              Key Features                                  │
│                                                            │
│   ┌────────────────────────────────────────────────────┐  │
│   │                                                    │  │
│   │         [Animated Visualization]                   │  │
│   │                                                    │  │
│   │    Blockchain-Powered Chain of Custody            │  │
│   │                                                    │  │
│   │    Every evidence interaction is permanently      │  │
│   │    recorded on an immutable ledger, ensuring      │  │
│   │    transparency and legal defensibility.          │  │
│   │                                                    │  │
│   └────────────────────────────────────────────────────┘  │
│                                                            │
│              [← Previous] ● ○ ○ ○ [Next →]                 │
│                                                            │
│                          [Skip Tour] [Next →]              │
│                                                            │
│              ━━━━━━━━━━━━━━━                               │
│              Progress: 3 of 4                              │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**Step 3: Setup Preferences:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│              Customize Your Experience                     │
│                                                            │
│   Notifications                                            │
│   ☑ Email notifications for custody transfers              │
│   ☑ Push notifications for urgent alerts                   │
│   □ Daily summary reports                                  │
│                                                            │
│   Default Dashboard View                                   │
│   ( ) Recent Evidence                                      │
│   (●) Active Cases                                         │
│   ( ) Statistics                                           │
│                                                            │
│   Theme                                                    │
│   (●) Dark Mode (Recommended)                              │
│   ( ) Light Mode                                           │
│   ( ) Auto (System preference)                             │
│                                                            │
│                          [Skip] [Complete Setup →]         │
│                                                            │
│              ━━━━━━━━━━━━━━━                               │
│              Progress: 4 of 4                              │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**Step 4: Success Screen:**
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│                       ✓                                    │
│                                                            │
│              You're All Set!                               │
│                                                            │
│     Your account is ready. Start managing evidence         │
│     with confidence and transparency.                      │
│                                                            │
│                                                            │
│              [Go to Dashboard]                             │
│                                                            │
│                                                            │
│              Need help? [View Tutorial] [Contact Support]  │
│                                                            │
│              ━━━━━━━━━━━━━━━                               │
│              Setup Complete!                               │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

---

## 8. Responsive Behavior

### 8.1 Breakpoints

```
Mobile Small: 320px - 479px
Mobile: 480px - 767px
Tablet: 768px - 1023px
Desktop: 1024px - 1439px
Desktop Large: 1440px+
```

### 8.2 Layout Adaptations

**Navigation:**
- Desktop: Side navigation + top header
- Tablet: Collapsible side nav (hamburger icon)
- Mobile: Bottom tab bar + top header (hamburger for menu)

**Evidence Cards:**
- Desktop: 3-column grid
- Tablet: 2-column grid
- Mobile: 1-column stack

**Tables:**
- Desktop: Full table with all columns
- Tablet: Hide less important columns (e.g., tags)
- Mobile: Card-based list view (stack fields vertically)

**Modals:**
- Desktop: 600px max-width, centered
- Tablet: 80% width, centered
- Mobile: Full-screen overlay

**Forms:**
- Desktop: Multi-column layout (2-3 columns)
- Tablet: 2-column or single column
- Mobile: Single column, full-width inputs

### 8.3 Touch Targets

- Minimum touch target size: 44px × 44px
- Button padding adjusted for mobile: 16px 24px
- Increased spacing between interactive elements on mobile: 12px min
- Swipe gestures: Swipe right to go back, swipe left for actions

---

## 9. Accessibility

### 9.1 WCAG 2.1 AA Compliance

**Color Contrast:**
- Normal text: 4.5:1 minimum
- Large text (18pt+): 3:1 minimum
- UI components: 3:1 minimum
- Tested with: WebAIM Contrast Checker

**Keyboard Navigation:**
- All interactive elements accessible via Tab key
- Focus indicators: 2px solid Accent 500 ring
- Skip to main content link
- Logical tab order

**Screen Readers:**
- Semantic HTML (nav, main, article, aside)
- ARIA labels for icons and buttons
- Alt text for all images
- Form labels properly associated

**Motion & Animation:**
- Respect prefers-reduced-motion setting
- No auto-playing videos
- Pause/stop controls for animations
- Subtle, non-distracting transitions

### 9.2 Accessible Components

**Buttons:**
- Minimum size: 44px × 44px
- Clear labels (no icon-only buttons without ARIA labels)
- Disabled state clearly indicated
- Focus visible on keyboard navigation

**Forms:**
- Labels for all inputs
- Error messages associated with fields (ARIA)
- Required fields marked with *
- Help text provided where needed

**Modals:**
- Focus trapped within modal
- Escape key closes modal
- Focus returns to trigger element on close

**Tables:**
- Column headers properly marked (<th>)
- Row headers where appropriate
- Caption or summary for complex tables

---

## 10. Design Tokens

### 10.1 JSON Format (Design System Export)

```json
{
  "color": {
    "primary": {
      "900": "#0A1628",
      "800": "#1A2942",
      "700": "#2A3F5F",
      "600": "#3D5A80",
      "500": "#5B7C99",
      "400": "#7B9BB3",
      "300": "#9BB5CC",
      "200": "#C4D7E6",
      "100": "#E5EEF5"
    },
    "accent": {
      "700": "#4C1D95",
      "600": "#6D28D9",
      "500": "#8B5CF6",
      "400": "#A78BFA",
      "300": "#C4B5FD"
    },
    "success": {
      "700": "#0D4D3B",
      "600": "#167D5A",
      "500": "#22C55E",
      "400": "#4ADE80",
      "300": "#86EFAC"
    },
    "error": {
      "700": "#7F1D1D",
      "600": "#B91C1C",
      "500": "#EF4444",
      "400": "#F87171",
      "300": "#FCA5A5"
    },
    "warning": {
      "700": "#7C2D12",
      "600": "#C2410C",
      "500": "#F97316",
      "400": "#FB923C",
      "300": "#FDBA74"
    },
    "gray": {
      "900": "#0F172A",
      "800": "#1E293B",
      "700": "#334155",
      "600": "#475569",
      "500": "#64748B",
      "400": "#94A3B8",
      "300": "#CBD5E1",
      "200": "#E2E8F0",
      "100": "#F1F5F9",
      "50": "#F8FAFC"
    }
  },
  "spacing": {
    "xs": "4px",
    "sm": "8px",
    "md": "16px",
    "lg": "24px",
    "xl": "32px",
    "2xl": "40px",
    "3xl": "48px",
    "4xl": "64px",
    "5xl": "80px",
    "6xl": "96px"
  },
  "typography": {
    "fontFamily": {
      "primary": "Inter, sans-serif",
      "monospace": "JetBrains Mono, monospace",
      "display": "Poppins, sans-serif"
    },
    "fontSize": {
      "display1": "56px",
      "display2": "48px",
      "h1": "36px",
      "h2": "30px",
      "h3": "24px",
      "h4": "20px",
      "bodyLarge": "18px",
      "bodyRegular": "16px",
      "bodySmall": "14px",
      "caption": "12px"
    },
    "lineHeight": {
      "display1": "64px",
      "display2": "56px",
      "h1": "44px",
      "h2": "38px",
      "h3": "32px",
      "h4": "28px",
      "bodyLarge": "28px",
      "bodyRegular": "24px",
      "bodySmall": "20px",
      "caption": "16px"
    },
    "fontWeight": {
      "regular": 400,
      "medium": 500,
      "semibold": 600,
      "bold": 700
    }
  },
  "borderRadius": {
    "sm": "4px",
    "md": "8px",
    "lg": "12px",
    "xl": "16px",
    "full": "9999px"
  },
  "shadow": {
    "sm": "0 2px 4px rgba(0, 0, 0, 0.2)",
    "md": "0 4px 8px rgba(0, 0, 0, 0.2)",
    "lg": "0 8px 16px rgba(0, 0, 0, 0.3)",
    "xl": "0 16px 32px rgba(0, 0, 0, 0.5)"
  }
}
```

---

## 11. Animation & Micro-interactions

### 11.1 Transitions

```css
/* Default transition */
transition: all 0.2s ease;

/* Fade in/out */
transition: opacity 0.3s ease;

/* Slide in */
transition: transform 0.3s ease;

/* Button hover */
transition: background-color 0.2s ease, transform 0.1s ease;
```

### 11.2 Keyframe Animations

**Pulse (for pending status badges):**
```css
@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.7; }
}
animation: pulse 2s ease-in-out infinite;
```

**Glow (for verification badges):**
```css
@keyframes glow {
  0%, 100% { box-shadow: 0 0 8px rgba(34, 197, 94, 0.4); }
  50% { box-shadow: 0 0 16px rgba(34, 197, 94, 0.6); }
}
animation: glow 3s ease-in-out infinite;
```

**Fade in from bottom:**
```css
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
animation: fadeInUp 0.4s ease;
```

### 11.3 Loading States

**Spinner:**
```css
@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
animation: spin 1s linear infinite;
```

**Skeleton Loader:**
- Background: Gray 800
- Shimmer: Linear gradient moving left to right
- Used for: Cards, tables, list items during data fetch

---

## 12. Iconography

### 12.1 Icon Library

**Primary Library:** Lucide Icons (https://lucide.dev)

**Common Icons:**
- Navigation: Home, Search, Bell, User, Menu, X
- Evidence: Camera, Film, Mic, File, Package
- Actions: Upload, Download, Check, X, Edit, Trash
- Status: CheckCircle, Clock, AlertTriangle, AlertOctagon
- Blockchain: Link, Lock, Unlock, Shield, Key
- UI: ChevronRight, ChevronDown, ArrowUp, ArrowDown, MoreVertical

### 12.2 Icon Sizes

- Small: 16px (in-line with text)
- Medium: 20px (buttons, nav items)
- Large: 24px (page headers)
- Extra Large: 32px-48px (feature highlights, empty states)

### 12.3 Icon Usage

- Always provide alt text or ARIA labels
- Use consistent stroke width: 2px
- Color: Inherit from parent or use semantic colors
- Hover states: Lighten color or scale slightly (1.05x)

---

## 13. Illustration Style

### 13.1 Visual Language

**Blockchain & Tech Theme:**
- 3D isometric style (similar to reference images)
- Glowing neon accents (purple, blue, teal)
- Geometric shapes (cubes, hexagons, nodes)
- Connected network patterns
- Gradient backgrounds (dark to darker)

**Empty States:**
- Friendly, simple line illustrations
- Monochromatic (gray scale)
- 200-300px size
- Centered with supporting text below

**Error States:**
- Alert icons with red/orange tones
- Clear, action-oriented messaging
- [Retry] or [Go Back] CTAs

**Success States:**
- Checkmark icons with green tones
- Celebratory but professional
- Clear next steps

---

## 14. Marketing & Promotional Materials

### 14.1 Social Media Assets

**Color Palette:**
- Primary: Accent 500 (purple)
- Secondary: Primary 700 (dark navy)
- Accent highlights: Success 500 (green), Warning 500 (orange)

**Post Templates:**
- Feature announcements: Dark background, glowing accent elements
- Case studies: Professional photo + overlay with stats
- Tips & tutorials: Icon + headline + short description

**Dimensions:**
- Instagram: 1080×1080 (square), 1080×1920 (story)
- Twitter: 1200×675
- LinkedIn: 1200×627

### 14.2 Slide Deck Template

**Title Slide:**
- Dark background (Primary 900)
- Large logo + wordmark
- Subtitle with gradient text effect

**Content Slides:**
- 60/40 layout: Content left, visual right
- Bullet points with Accent 500 markers
- Charts/graphs with brand colors

**Closing Slide:**
- CTA: Schedule Demo, Contact Sales
- Website URL, social media handles

---

## 15. Print Materials (Optional)

### 15.1 Business Cards

- Background: Primary 900
- Logo: Full color (purple accent)
- Text: White, Inter Regular
- QR Code: Link to website

### 15.2 Brochures

- Cover: Dark with blockchain visualization
- Interior: Product features with screenshots
- Back: Contact info, social proof

---

## Appendix: Design File Organization

```
/design-system
  /colors
    - palette.json
    - semantic-colors.md
  /typography
    - fonts (Inter, JetBrains Mono, Poppins)
    - type-scale.json
  /components
    - buttons.figma
    - forms.figma
    - cards.figma
    - navigation.figma
    - modals.figma
    - tables.figma
  /layouts
    - dashboard.figma
    - evidence-detail.figma
    - search.figma
    - landing-page.figma
  /icons
    - lucide-icon-set.svg
  /illustrations
    - blockchain-network.svg
    - empty-states.svg
  /prototypes
    - onboarding-flow.figma
    - evidence-registration-flow.figma
    - custody-transfer-flow.figma
```

---

## Design Review & Approval

| Stakeholder | Role | Approval Date | Signature |
|-------------|------|---------------|-----------|
| Design Lead | Visual design & UX | | |
| Product Manager | Feature alignment | | |
| Engineering Lead | Technical feasibility | | |
| Accessibility Specialist | WCAG compliance | | |

---

**End of Design Document**
