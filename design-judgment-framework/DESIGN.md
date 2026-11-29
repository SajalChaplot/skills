---

> Historical presentation specification retained for compatibility. It describes the earlier document/workbench implementation, not the v1.4 framework direction. New design decisions follow SKILL.md and references/THINKING_PROTOCOL.md.
name: "Design Judgment review workspace"
description: "Restrained light controls for evidence-aware artifact review."
colors:
  accent: "#165a52"
  accent-hover: "#104a44"
  accent-tint: "#e9f4f0"
  ink: "#19252d"
  secondary: "#495963"
  canvas: "#f6f8f8"
  white: "#fff"
  line: "#ced8dd"
  line-light: "#e5ebed"
  focus: "#0866bf"
  attention-tint: "#fff4e5"
  danger: "#9e3035"
  danger-tint: "#fff0f0"
  workbench-canvas: "#f5f8f7"
  workbench-line: "#d3dedd"
  workbench-control-line: "#afc1be"
  workbench-visual: "#edf3f1"
  workbench-tag-ink: "#3d5350"
  workbench-warning: "#80480f"
typography:
  headline:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, Arial, sans-serif"
    fontSize: "clamp(28px, 3vw, 38px)"
    fontWeight: 790
    lineHeight: 1.17
    letterSpacing: "-0.035em"
  headline-prototype:
    fontFamily: "system-ui, sans-serif"
    fontSize: "clamp(26px, 4vw, 42px)"
    lineHeight: 1.2
    letterSpacing: "-0.03em"
  artifact-title:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, Arial, sans-serif"
    fontSize: "21px"
    lineHeight: 1.3
    letterSpacing: "-0.026em"
  body:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, Arial, sans-serif"
    fontSize: "15px"
    lineHeight: 1.55
  body-reading:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, Arial, sans-serif"
    fontSize: "15px"
    lineHeight: 1.75
  body-prototype:
    fontFamily: "system-ui, sans-serif"
    fontSize: "16px"
    lineHeight: 1.6
  label:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, Arial, sans-serif"
    fontSize: "13px"
    fontWeight: 720
    lineHeight: 1.2
  metadata:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, Arial, sans-serif"
    fontSize: "12px"
    fontWeight: 720
    lineHeight: 1.4
  workbench-headline:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "26px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.03em"
  workbench-body:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "15px"
    lineHeight: 1.5
  workbench-summary:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "13px"
    lineHeight: 1.6
  workbench-label:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "13px"
    fontWeight: 650
    lineHeight: 1.35
  workbench-tag:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "11px"
    fontWeight: 650
    lineHeight: 1.45
rounded:
  compact: "6px"
  control: "8px"
  surface: "10px"
  artifact: "12px"
  dialog: "13px"
  workbench-control: "7px"
  workbench-tag: "5px"
  workbench-inline-reference: "9px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "20px"
  section: "24px"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.white}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "10px 14px"
  button-primary-hover:
    backgroundColor: "{colors.accent-hover}"
  button-secondary:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "10px 14px"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "10px 14px"
  input-review:
    backgroundColor: "{colors.white}"
    rounded: "{rounded.control}"
    padding: "10px 12px"
  nav-item:
    backgroundColor: "transparent"
    rounded: "{rounded.control}"
    padding: "10px 12px"
  nav-item-current:
    backgroundColor: "{colors.accent-tint}"
  status-chip:
    typography: "{typography.metadata}"
    rounded: "{rounded.compact}"
    padding: "4px 9px"
  artifact-card:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.artifact}"
  policy-entry:
    padding: "15px"
  source-number:
    rounded: "{rounded.compact}"
    padding: "3px 9px"
  workbench-button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.white}"
    typography: "{typography.workbench-label}"
    rounded: "{rounded.workbench-control}"
    padding: "9px 13px"
  workbench-decision:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.artifact}"
  workbench-tag:
    backgroundColor: "{colors.workbench-visual}"
    textColor: "{colors.workbench-tag-ink}"
    typography: "{typography.workbench-tag}"
    rounded: "{rounded.workbench-tag}"
    padding: "3px 7px"
  artifact-dialog:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.dialog}"
---

# Design System: Design Judgment review workspace

## Overview

**Creative North Star: "Restrained light review workspace"**

Inherit the v1.2.1 restrained light identity selected by the user. System typography, quiet neutral surfaces and a muted teal accent keep decisions, evidence and artifact content easy to scan. The workspace is deliberately practical and portable offline.

The recurring interaction is inspect → enlarge → return to the same control. Layout and controls support long evidence, visible review state and explicit human approval without making the interface compete with the artifact.

The connected workbench extends this identity with a visual-first decision stream and short reason, trade-off and uncertainty summaries. Its outline, contextual references and return controls keep the current artifact available while reviewers inspect supporting depth. The original record interface remains the complete fallback.

**Key Characteristics:**
- Restrained light surfaces with a single muted teal accent.
- Readable system type, visible evidence and labeled review states.
- Contained artifacts, predictable controls and keyboard focus continuity.

## Colors

The palette uses dark blue-gray text, white surfaces, a cool light canvas and a restrained teal accent. The frontmatter records the source values; status tints support text labels rather than replacing them.

### Primary
- **Muted teal:** Primary actions, links, progress and selected navigation.
- **Deep teal:** Primary-button hover state.
- **Pale teal:** Selected navigation and quiet emphasis.

### Neutral
- **Ink:** Headings and primary interface text.
- **Secondary blue-gray:** Descriptions, labels and metadata.
- **Cool canvas / White:** Page background and content surfaces.
- **Structural line / Light line:** Container boundaries and internal dividers.

### State and accessibility
- **Focus blue:** The visible keyboard-focus outline.
- **Warm attention tint:** Pending and provisional state backgrounds.
- **Error red / Pale error tint:** Prototype validation and revision, blocked or stale states.

The `workbench-*` palette additions are scoped to the connected view: a slightly greener canvas and boundary, a shared control border, a pale visual/tag surface, muted tag ink and brown uncertainty text. Existing teal, ink, focus blue, white and attention tint retain their inherited roles.

**The Evidence Visibility Rule.** Keep source type, evidence level, artifact version and review state visible beside the content they qualify.

## Typography

**Body Font:** System UI with platform and sans-serif fallbacks. The prototype uses the shorter system-ui/sans-serif stack. Both remain available offline.

The hierarchy is compact and functional. Heavier titles anchor long review content; smaller metadata remains clearly separated from body reading.

### Hierarchy
- **Headline:** Fluid workspace heading; the mobile override is 29px. The prototype has its own fluid headline role.
- **Artifact title:** Medium-sized heading for each independent review artifact; reduced to 19px at the narrowest workspace breakpoint.
- **Body:** Interface copy uses the body role. Longer artifact paragraphs use the body-reading role. Introductory descriptions use 16px/1.65 and the prototype uses body-prototype.
- **Label / Metadata:** Compact button labels, tags, versions and source qualifiers. Use tabular numerals for counts, weights and zoom values.

Connected-view roles use the same system family with a shorter fallback stack: a fixed workspace headline (25px on narrow screens), body, compact decision summary, control label and state tag. These `workbench-*` roles preserve the denser implementation without changing inherited artifact and prototype roles.

The token frontmatter is normative for these roles. Avoid adding display typography to this operating interface.

## Layout

The workspace uses a persistent left navigation (280px) and a fluid reading area, with content capped at 1340px. Content side padding is fluid (20–42px); artifact bodies use fluid internal side padding (17–30px). Artifact cards stack with a 22px gap, and their content blocks use a 26px gap. Source rows and metadata stay with the artifact they explain.

At 1050px and below, navigation narrows to 245px and optional toolbar actions move to a More menu. At 810px and below, navigation becomes an off-canvas drawer, content side padding becomes 18px and review fields stack. At 490px and below, toolbar controls and headings become more compact while actions remain available. The closed mobile drawer is hidden and inert. Opening it makes the workspace inert, locks page scrolling and focuses navigation search; closing it restores access and the menu button when appropriate. Section selection focuses the main content.

The prototype uses a 220px navigation column and a 1300px overall cap, with a 280px navigation variant for board layouts. At 650px and below, its navigation becomes a horizontal scrolling row. Text content is bounded to 65ch. Tables scroll inside named, keyboard-focusable regions rather than widening the page; visual cards use responsive grids.

The connected workbench uses a sticky app bar (72px), a continuous outline (218px) and a contextual reference column (350px) around the artifact stream. At 1600px the side columns widen to 238px/400px; at 1180px they narrow to 190px/310px and summaries stack. At 1020px the reference moves inline immediately after the active artifact, with a Return to artifact control; the outline is 180px. At 700px the outline becomes a modal drawer and the app bar is 65px. Outline links scroll within the same document. Pinned comparisons persist while browsing another artifact. Back restores the saved artifact, reference state and scroll position; Return restores the artifact position and heading focus.

## Elevation & Depth

Most surfaces are flat: white content sits on a cool canvas with thin borders and tonal distinctions. Elevation is reserved for dialogs, the More menu, the mobile drawer and toast feedback. The shared overlay shadow is recorded in the sidecar; dialog backdrops darken the surrounding workspace. The tiny selected-navigation shadow inside schematic wireframes belongs to the artifact rendering, not the main interface.

Motion is limited to smooth page scrolling and the mobile drawer's short transform transition. Reduced-motion preference disables smooth scrolling and reduces transition and animation duration.

The connected view remains flat beside the artifact. Its enlarged visual uses the workbench dialog shadow recorded in the sidecar; its drawer uses a short ease-out transition. Context navigation restores position immediately. Reduced-motion preference removes its transitions and animations.

**The Inspect and Return Rule.** Enlarging an artifact preserves a clear close action and returns keyboard focus to its invoking control.

## Shapes

Use gently rounded controls and containers. Compact tags and prototype controls use the compact radius, workspace buttons, navigation and form fields use the control radius, and overview/visual containers use the surface radius. Artifact cards and dialogs have their own slightly larger radii. Thin boundaries and clipped artifact containers keep long content contained. The current implementation softens callouts and quotations to a uniform 1px left border.

Connected-view controls use the scoped control radius, tags and related links use the scoped tag radius, and the inline reference uses the scoped inline-reference radius. Decision surfaces retain the inherited artifact radius. These additions apply to the workbench, not the preserved full-record controls.

## Components

### Buttons

Solid teal marks primary actions; white bordered buttons handle secondary actions, and transparent ghost buttons keep low-priority actions quiet. Workspace buttons have a 42px minimum height, with a 36px small variant. Hover changes the fill; keyboard focus has a 3px outline and 3px offset. Preserve text labels when adapting controls for smaller screens.

### Inputs and review fields

Native light inputs, selects and resizable textareas use explicit text colors and visible borders. Review selects have a 45px minimum height; textareas start at 88px. Search has a 43px minimum height. Labels remain associated with controls, and helper text explains the expected review. Status and notes are saved locally for the artifact version and exported as review JSON.

### Navigation

Project-defined sections generate the left navigation. Search filters those sections. Selected navigation uses pale teal, a border and heavier text; hover uses a neutral tint. Status dots supplement section text and counts. Keep tablet More actions and mobile drawer controls reachable and keyboard operable.

### Chips and source rows

Review, evidence and source-type chips pair text with a restrained background and border. Reviewed, pending and stale states have distinct color treatments with explicit labels. Numbered source rows expose a source link and contextual description. Preserve these qualifiers during content updates.

### Artifact cards and enlargement

Each bordered white artifact groups its title, summary, version, evidence metadata, content and local review form. Images, IA, wireframes and clickable prototypes offer enlargement when supported. Native dialogs have a labeled title, close action, scrollable body and keyboard zoom (+, −, 0) for the artifact viewer; Escape closes the dialog.


### Policy controls and approval

Labeled native range controls reveal parameter values and illustrative principle priorities. Principle checkboxes preserve context, exceptions and source references. Editing clears approval and creates a draft with a new version. Human approval requires an approver name and an explicit approval statement; export binds the receipt to the version and a SHA-256 content digest. When hashing is unavailable, the interface directs proposal export and the documented approval command. Export does not activate a running policy. Iteration-policy preview controls remain a separate local export.

### Clickable prototype

The embedded prototype is sandboxed with script execution only. It uses the inherited light palette, explicit navigation, labeled fields and visible validation. Success, empty, loading and failure states remain simulated review artifacts. Submitted values stay in memory until reset or close. Enlarged prototype viewing uses the same dialog and return-focus pattern as other visuals.

### Connected decision and reference

Lead each decision surface with the selected direction and visual, followed by Why this choice, Trade-off and a visibly qualified uncertainty strip. Evidence, rationale, pinned alternatives and version-bound feedback open in the adjacent reference pane; on narrow screens the same pane sits after the active artifact. Selecting a reference does not change the chosen direction. Keep Back and Return to artifact available for context recovery. Complete original artifact disclosures and the full-record link preserve all source records and policy controls. The workbench uses its scoped button and tag variants; review feedback remains separate from policy approval.

## Do's and Don'ts

### Do:
- **Do** preserve the selected restrained light identity and explicit light color scheme.
- **Do** keep evidence labels, artifact versions and review feedback readable beside the artifact.
- **Do** preserve visible focus, labeled controls, named table scrolling regions and reduced-motion support.
- **Do** keep navigation and import, export and policy actions reachable at every supported width.
- **Do** treat policy edits as a new draft, with explicit human approval tied to its version and content.

### Don't:
- **Don't** replace the inherited system typography or introduce decorative imagery into the review workspace.
- **Don't** represent heuristic principle priorities or simulated prototype outcomes as measured evidence.
- **Don't** let long tables, images or embedded prototypes force the whole page to overflow.
- **Don't** imply that a local export changes an active policy or contacts a running agent.
