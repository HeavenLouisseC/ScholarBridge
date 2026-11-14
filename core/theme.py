"""
Scholar-Bridge Unified Design System & Theme Engine
Provides centralized design tokens, semantic color schemes, typography scales,
spacing variables, and responsive layout helpers for the Scholar-Bridge UI.
"""

class Theme:
    # -------------------------------------------------------------------------
    # 1. CORE PALETTE & BRAND IDENTITY (Dark Modern Campus Marketplace)
    # -------------------------------------------------------------------------
    # Backgrounds & Surfaces
    BG_DARK            = (0.047, 0.055, 0.078, 1.0)  # #0C0E14 Deep space canvas
    SURFACE_PRIMARY    = (0.078, 0.090, 0.125, 1.0)  # #141720 Card & container base
    SURFACE_SECONDARY  = (0.110, 0.125, 0.173, 1.0)  # #1C202C Elevated tile / header
    SURFACE_INPUT      = (0.063, 0.071, 0.102, 1.0)  # #10121A Input field background
    SURFACE_HOVER      = (0.141, 0.161, 0.220, 1.0)  # #242938 Hover / Active highlight
    SURFACE_OVERLAY    = (0.030, 0.035, 0.050, 0.85) # Semi-transparent modal backdrop

    # Brand Accent (Scholar Violet / Indigo)
    PRIMARY            = (0.420, 0.350, 0.880, 1.0)  # #6B5AE0 Vibrant brand accent
    PRIMARY_HOVER      = (0.350, 0.280, 0.800, 1.0)  # #5947CC Pressed / Hover state
    PRIMARY_LIGHT      = (0.550, 0.480, 0.950, 1.0)  # #8C7BF2 Highlights & active badges
    PRIMARY_GLOW       = (0.420, 0.350, 0.880, 0.20) # Soft aura / selection background
    PRIMARY_BG         = (0.420, 0.350, 0.880, 0.15) # Soft violet pill background

    # Semantic Status Colors
    SUCCESS            = (0.080, 0.720, 0.480, 1.0)  # #14B87A Escrow & verified green
    SUCCESS_HOVER      = (0.100, 0.800, 0.530, 1.0)  # #19CC87 Pressed success state
    SUCCESS_BG         = (0.080, 0.720, 0.480, 0.15) # Soft success pill background
    WARNING            = (0.960, 0.620, 0.050, 1.0)  # #F59E0D Star ratings & warnings
    WARNING_BG         = (0.960, 0.620, 0.050, 0.15) # Soft rating pill background
    DANGER             = (0.920, 0.260, 0.300, 1.0)  # #EB424D Errors, logout, withdrawals
    DANGER_HOVER       = (0.960, 0.320, 0.360, 1.0)  # #F5525C Pressed danger state
    DANGER_BG          = (0.920, 0.260, 0.300, 0.15) # Soft danger pill background
    INFO               = (0.200, 0.600, 0.950, 1.0)  # #3399F2 General informational items
    INFO_BG            = (0.200, 0.600, 0.950, 0.15) # Soft info pill background

    # Typography & Content Colors (High-Contrast WCAG 2.1 AA Compliant)
    TEXT_PRIMARY       = (0.970, 0.980, 0.990, 1.0)  # #F7FAFC Crisp white for headings & text
    TEXT_SECONDARY     = (0.750, 0.790, 0.860, 1.0)  # #C0C9DB Subtitles & secondary body
    TEXT_MUTED         = (0.500, 0.550, 0.640, 1.0)  # #808CA3 Captions, timestamps & hints
    TEXT_DISABLED      = (0.350, 0.390, 0.470, 1.0)  # #596378 Inactive & disabled text
    TEXT_ON_PRIMARY    = (1.000, 1.000, 1.000, 1.0)  # Pure white on brand buttons

    # Borders & Dividers
    BORDER_SUBTLE      = (1.000, 1.000, 1.000, 0.08) # Hairline card borders
    BORDER_MEDIUM      = (1.000, 1.000, 1.000, 0.16) # Input & container outlines
    BORDER_PRIMARY     = (0.420, 0.350, 0.880, 0.50) # Focused input active border

    # -------------------------------------------------------------------------
    # 2. RESPONSIVE BREAKPOINTS & LAYOUT CONSTRAINTS
    # -------------------------------------------------------------------------
    MAX_CONTAINER_WIDTH = 920   # Maximum desktop content width in dp
    MAX_MODAL_WIDTH     = 480   # Maximum modal dialog width in dp
    MAX_FORM_WIDTH      = 440   # Maximum login/signup card width in dp
    BREAKPOINT_TABLET   = 600   # Viewport width threshold for tablet
    BREAKPOINT_DESKTOP  = 960   # Viewport width threshold for desktop

    @classmethod
    def is_desktop(cls, width):
        return width >= cls.BREAKPOINT_DESKTOP

    @classmethod
    def is_tablet(cls, width):
        return cls.BREAKPOINT_TABLET <= width < cls.BREAKPOINT_DESKTOP

    @classmethod
    def is_mobile(cls, width):
        return width < cls.BREAKPOINT_TABLET

    @classmethod
    def clamp_width(cls, window_width, max_w=920, margin=0.92):
        """Returns the optimal responsive width for the current window."""
        return min(window_width * margin, max_w)
