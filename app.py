"""
CISC 121 – Binary Search Visualizer: "BINARY FROG"

This program uses Python and Gradio to visualize the binary search algorithm
as a frog hopping across lily pads. It demonstrates core ideas of
computational thinking: decomposition, pattern recognition, abstraction,
and algorithm design.

Main ideas:
- The underlying data is a sorted list of integers [1, 2, ..., n].
- Binary search repeatedly picks the middle, compares it to the target,
  and discards half of the remaining values.
- The frog's movement and the changing lily pad colors show this process.
"""

import time
import gradio as gr


# ================================================================
# 1. Core Binary Search Logic (no graphics, just algorithm)
# ================================================================

def binary_search_steps(arr, target):
    """
    Perform binary search on a sorted list `arr` to find `target`.

    Instead of returning just the final index, this function records
    each step of the algorithm so that the GUI can animate it.

    Returns:
        steps: list of dicts, each containing:
            - low: current low index
            - mid: current mid index
            - high: current high index
            - guess: value at arr[mid]
            - result: "go left", "go right", or "found"
        found: bool, True if target is in the list, False otherwise
    """
    steps = []
    low, high = 0, len(arr) - 1
    found = False

    while low <= high:
        # Choose the middle index of the current search range
        mid = (low + high) // 2
        guess = arr[mid]

        # Decide the result at this step
        if guess == target:
            result = "found"
            found = True
        elif guess < target:
            result = "go right"
        else:
            result = "go left"

        # Record this step for visualization
        steps.append(
            {
                "low": low,
                "mid": mid,
                "high": high,
                "guess": guess,
                "result": result,
            }
        )

        # Adjust search range or stop if found
        if guess == target:
            break
        elif guess < target:
            low = mid + 1
        else:
            high = mid - 1

    return steps, found


# This is the code snippet we show on the page (plain Python version)
BINARY_SEARCH_CODE = """def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]

        if guess == target:
            return mid      # found!
        elif guess < target:
            low = mid + 1   # search in the right half
        else:
            high = mid - 1  # search in the left half

    return -1               # not found
"""


# ================================================================
# 2. Global CSS for the Lily Pond + Frog (visual design)
# ================================================================

CSS = """
<style>
/* Pixel water background for the whole page (stripy look) */
body {
    background:
        repeating-linear-gradient(
            45deg,
            #3ec5ff 0px,
            #3ec5ff 6px,
            #2fb0f3 6px,
            #2fb0f3 12px
        );
}

/* Big cartoon arcade-style title */
.binary-frog-title {
    margin-top: 8px;
    text-align: center;
    font-size: 9rem;              /* huge title for game feel */
    font-weight: 900;
    color: #facc15;
    text-shadow:
        4px 4px 0 #f97316,
        8px 8px 0 #7c2d12;
    letter-spacing: 0.18em;
    font-family: "Comic Sans MS", "Trebuchet MS", system-ui, sans-serif;
    text-transform: uppercase;
    line-height: 1.0;
}

/* Main water "card" container */
.app-container {
    max-width: 1100px;
    margin: 0 auto;
    background:
        repeating-linear-gradient(
            45deg,
            #56d0ff 0px,
            #56d0ff 6px,
            #35b5f1 6px,
            #35b5f1 12px
        );
    border-radius: 24px;
    padding: 24px 20px;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.35);
    border: 3px solid #1f4e8c;
}

/* Darker water strip behind the lilies */
.array-row {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 18px;
    margin: 14px 0 6px 0;
    flex-wrap: wrap;
    padding: 18px 14px;
    border-radius: 18px;
    background:
        repeating-linear-gradient(
            45deg,
            #1c5fa0 0px,
            #1c5fa0 6px,
            #14467a 6px,
            #14467a 12px
        );
    box-shadow: inset 0 0 0 2px rgba(10, 37, 64, 0.65);
}

/* Each lily pad: same-size circular pad */
.cell {
    position: relative;
    width: 3.4rem;
    height: 3.4rem;
    border-radius: 50%;
    box-sizing: border-box;

    display: flex;
    align-items: center;
    justify-content: center;

    font-family: "Courier New", monospace;
    font-size: 1.3rem;

    background:
        linear-gradient(90deg, #2f9f55 0%, #48c774 50%, #2f9f55 100%);
    box-shadow:
        0 0 0 3px #1f6b3b,
        0 6px 0 #14532d,
        0 8px 8px rgba(0, 0, 0, 0.45);
    border: 2px solid #14532d;
}

/* Little notch so it feels like a lily pad */
.cell::before {
    content: "";
    position: absolute;
    width: 40%;
    height: 40%;
    background: #2f9f55;
    border-radius: 50%;
    right: -12%;
    top: 25%;
    box-shadow: inset -2px -2px 0 rgba(0, 0, 0, 0.25);
}

/* Greyed-out lily pads (discarded half) */
.cell-grey {
    background:
        linear-gradient(90deg, #a0aec0 0%, #cbd5e0 50%, #a0aec0 100%);
    border-color: #4a5568;
    box-shadow:
        0 0 0 3px #4a5568,
        0 6px 0 #2d3748,
        0 8px 8px rgba(0, 0, 0, 0.4);
}
.cell-grey::before {
    background: #a0aec0;
}

/* Compare-phase highlighting: left half vs right half */
.cell-compare-left {
    box-shadow:
        0 0 0 4px rgba(74, 222, 128, 0.85),
        0 6px 0 #14532d,
        0 8px 12px rgba(0, 0, 0, 0.55);
}
.cell-compare-right {
    box-shadow:
        0 0 0 4px rgba(192, 132, 252, 0.85),
        0 6px 0 #4c1d95,
        0 8px 12px rgba(0, 0, 0, 0.55);
}

/* Next middle highlight (circle where frog will jump next – green throb) */
.cell-next {
    box-shadow:
        0 0 0 4px rgba(74, 222, 128, 0.95),
        0 0 18px 8px rgba(34, 197, 94, 0.95),
        0 6px 0 #1e293b,
        0 8px 12px rgba(0, 0, 0, 0.75);
    animation: next-throb 0.9s ease-in-out infinite alternate;
}

/* Golden Lily highlight when target is found */
.cell-golden {
    background:
        radial-gradient(circle at 30% 20%, #fefcbf 0%, #faf089 40%, #ecc94b 70%, #b7791f 100%);
    border-color: #b7791f;
    box-shadow:
        0 0 0 3px #ecc94b,
        0 0 18px 6px rgba(246, 224, 94, 0.9);
    animation: golden-throb 1.2s ease-in-out infinite alternate;
}
.cell-golden::before {
    background: #f6e05e;
}

@keyframes golden-throb {
    from { transform: scale(1.0); }
    to   { transform: scale(1.09); }
}

/* Throb animation for the next middle lily */
@keyframes next-throb {
    from {
        transform: scale(1.0);
        box-shadow:
            0 0 0 3px rgba(74, 222, 128, 0.7),
            0 0 10px 4px rgba(34, 197, 94, 0.75),
            0 6px 0 #1e293b,
            0 8px 12px rgba(0, 0, 0, 0.6);
    }
    to {
        transform: scale(1.08);
        box-shadow:
            0 0 0 5px rgba(74, 222, 128, 1),
            0 0 22px 10px rgba(34, 197, 94, 1),
            0 6px 0 #0f172a,
            0 10px 16px rgba(0, 0, 0, 0.9);
    }
}

/* Number text on top of lily */
.num {
    position: relative;
    z-index: 2;
    color: #0b1120;
    text-shadow:
        1px 1px 0 #38a169,
        -1px 0 0 #38a169;
}

/* CSS frog that hops between lilies */
.frog {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 95%;
    height: 75%;
    transform: translate(-50%, -50%);
    box-sizing: border-box;
    pointer-events: none;
    z-index: 3;
    opacity: 0.8;  /* semi-transparent so the number is visible */

    /* Froggy body */
    background:
        linear-gradient(180deg, #b9fbc0 0%, #38a169 45%, #22543d 100%);
    border-radius: 40% 40% 45% 45%;
    box-shadow:
        0 0 0 2px #22543d,
        0 3px 0 #1c4532,
        0 4px 6px rgba(0, 0, 0, 0.45);
}

/* Eyes */
.frog::before,
.frog::after {
    content: "";
    position: absolute;
    top: -18%;
    width: 26%;
    height: 32%;
    background: #fefcbf;
    border-radius: 50% 50% 40% 40%;
    box-shadow: 0 0 0 1px #1a202c;
}
/* Left eye */
.frog::before {
    left: 8%;
    background:
        radial-gradient(circle at 60% 60%, #1a202c 0, #1a202c 40%, #fefcbf 41%);
}
/* Right eye */
.frog::after {
    right: 8%;
    background:
        radial-gradient(circle at 40% 60%, #1a202c 0, #1a202c 40%, #fefcbf 41%);
}

/* Slight tint when found */
.frog-found {
    filter: hue-rotate(8deg) brightness(1.15);
}

/* Hop animation: smooth arc from previous middle to new middle */
@keyframes frog-hop {
    0% {
        transform: translate(calc(-50% + var(--dx)), -50%);
        opacity: 0.4;
    }
    50% {
        transform: translate(calc(-50% + var(--dx)), -120%);
        opacity: 1.0;
    }
    100% {
        transform: translate(-50%, -50%);
        opacity: 0.8;
    }
}
.frog-hop {
    animation: frog-hop 1.0s cubic-bezier(0.23, 1, 0.32, 1);
}

/* First arrival: frog drops from top of screen onto initial middle */
@keyframes frog-drop {
    0% {
        transform: translate(-50%, -220%);
        opacity: 0.0;
    }
    80% {
        transform: translate(-50%, -40%);
        opacity: 0.9;
    }
    100% {
        transform: translate(-50%, -50%);
        opacity: 0.8;
    }
}
.frog-drop {
    animation: frog-drop 0.9s cubic-bezier(0.16, 1, 0.3, 1);
}

/* When not found: frog jumps off lily into water (downwards) */
@keyframes frog-splash {
    0% {
        transform: translate(-50%, -50%);
        opacity: 0.9;
    }
    40% {
        transform: translate(-50%, -10%);
        opacity: 0.9;
    }
    100% {
        transform: translate(-50%, 180%);
        opacity: 0.0;
    }
}
.frog-splash-anim {
    animation: frog-splash 0.9s ease-in forwards;
}

/* Water splash ripples */
.splash {
    position: absolute;
    top: 60%;
    left: 50%;
    width: 120%;
    height: 40%;
    transform: translate(-50%, -50%);
    border-radius: 50%;
    border: 3px solid rgba(255, 255, 255, 0.85);
    box-sizing: border-box;
    opacity: 0.0;
    pointer-events: none;
}
@keyframes splash-pulse {
    0% {
        transform: translate(-50%, -50%) scale(0.6);
        opacity: 0.0;
    }
    30% {
        opacity: 1.0;
    }
    100% {
        transform: translate(-50%, -50%) scale(1.5);
        opacity: 0.0;
    }
}
.splash-anim {
    animation: splash-pulse 0.9s ease-out forwards;
}

/* Status text area (outside water) */
.status-text {
    margin-top: 10px;
    text-align: center;
    font-size: 0.95rem;
    color: #ebf8ff;
    text-shadow: 1px 1px 0 #1a365d;
}

/* Big "game-like" win/lose text */
.status-big {
    margin-top: 10px;
    text-align: center;
    font-size: 4.8rem;            /* big game text */
    font-weight: 900;
    letter-spacing: 2px;
    line-height: 1.05;
}
.status-big-green {
    color: #4ade80;
    text-shadow:
        2px 2px 0 #166534,
        -2px 0 0 #14532d;
}
.status-big-red {
    color: #f56565;
    text-shadow:
        2px 2px 0 #742a2a,
        -2px 0 0 #742a2a;
}

/* Make the run button solid green and rounded */
#run-button {
    background-color: #22c55e !important;
    border-color: #15803d !important;
    color: #052e16 !important;
    font-weight: 700;
    font-size: 1rem;
    border-radius: 999px;
    padding: 0.6rem 1.6rem;
    box-shadow: 0 4px 0 #14532d;
}
#run-button:hover {
    background-color: #16a34a !important;
    transform: translateY(1px);
    box-shadow: 0 2px 0 #14532d;
}

.small-heading {
    font-size: 0.95rem;
    font-weight: 600;
    margin-bottom: 0.4rem;
}
</style>
"""


# ================================================================
# 3. Rendering Helpers: Pond + Frog + Status Text
# ================================================================

def render_pond_html(
    arr,
    step,
    ruled_out,
    is_found_step=False,
    phase="decision",
    dx="0%",
    target=None,
    next_mid=None,
):
    """
    Render the lily pond as HTML for one frame of the animation.

    Args:
        arr: list of integers being searched.
        step: dict with low, mid, high, guess, result.
        ruled_out: set of indices that are already discarded by the search.
        is_found_step: True if this is the final step where the target is found.
        phase: "drop", "check", "compare", "decision", or "splash".
        dx: horizontal distance for the frog hop (used in CSS).
        target: target value (only used for found styling).
        next_mid: index of the next middle the frog will jump to (for outline).
    """
    rows = ['<div class="app-container">', '<div class="array-row">']

    mid = step["mid"]

    for idx, value in enumerate(arr):
        cell_classes = ["cell"]

        # Apply grey-out style for indices that are already discarded
        if idx in ruled_out:
            cell_classes.append("cell-grey")

        # During compare phase, highlight left and right halves separately
        if phase == "compare":
            if step["low"] <= idx < step["mid"]:
                cell_classes.append("cell-compare-left")
            elif step["mid"] < idx <= step["high"]:
                cell_classes.append("cell-compare-right")

        # If this is the found step, make the middle lily golden (except in splash)
        if idx == mid and is_found_step and phase != "splash":
            cell_classes.append("cell-golden")

        # In decision phase, after grey-out, circle the next middle (if it exists)
        if (
            phase == "decision"
            and next_mid is not None
            and idx == next_mid
            and idx not in ruled_out
            and not is_found_step
        ):
            cell_classes.append("cell-next")

        cell_html = [f'<div class="{" ".join(cell_classes)}">']

        # Show the integer value on the lily pad
        cell_html.append(f'<span class="num">{value}</span>')

        # Frog + splash behavior: frog sits on the middle lily in various phases
        if idx == mid and phase in ("drop", "check", "compare", "decision", "splash"):
            frog_classes = ["frog"]
            if is_found_step and phase not in ("splash", "compare"):
                frog_classes.append("frog-found")

            # Choose animation based on the phase
            if phase == "drop":
                frog_classes.append("frog-drop")
            elif phase == "check":
                frog_classes.append("frog-hop")
            elif phase == "splash":
                frog_classes.append("frog-splash-anim")
            # in "compare" and "decision" the frog just sits (no extra animation)

            frog_class_str = " ".join(frog_classes)
            cell_html.append(
                f'<span class="{frog_class_str}" style="--dx: {dx};"></span>'
            )

            # Add a water splash only in the splash phase
            if phase == "splash":
                cell_html.append('<span class="splash splash-anim"></span>')

        cell_html.append("</div>")
        rows.append("".join(cell_html))

    rows.append("</div>")  # close array-row
    rows.append("</div>")  # close app-container

    return "\n".join(rows)


def build_status_html(
    step,
    phase,
    is_found_step,
    target,
    is_not_found_final=False,
):
    """
    Build the text status shown below the pond.

    This displays the current values of low, mid, high, and what
    the algorithm is doing in plain language.

    Args:
        step: dict with low, mid, high, guess, result.
        phase: current animation phase.
        is_found_step: True if this step found the target.
        target: target value the user asked for.
        is_not_found_final: True if this is final "not found" state.
    """
    # Human-readable description of what is happening
    if phase == "drop":
        action_text = "frog arrives on the starting lily..."
    elif phase == "check":
        action_text = "frog is checking this lily..."
    elif phase == "compare":
        action_text = "frog compares the left half and right half of the pond..."
    elif phase == "splash":
        action_text = "frog jumps into the water – Golden Lily not found (return -1)"
    else:
        # "decision" phase: show the algorithm's result text
        action_text = step["result"]

    base = (
        f'low = {step["low"]}, '
        f'high = {step["high"]}, '
        f'mid = {step["mid"]} (lily value = {step["guess"]}), '
        f'action = {action_text}'
    )

    parts = [f'<div class="status-text">{base}</div>']

    # Big game-style success or failure messages
    if is_found_step and target is not None and not is_not_found_final:
        parts.append(
            f'<div class="status-big status-big-green">'
            f'Golden Lily {target} was found!</div>'
        )

    if is_not_found_final:
        parts.append(
            '<div class="status-big status-big-red">'
            'Golden Lily was not found!</div>'
        )

    return "\n".join(parts)


# ================================================================
# 4. Animation: Tying Algorithm Steps to GUI Frames
# ================================================================

def animate_visualization(n, target, delay):
    """
    This function connects user input to the visualization.

    It:
    - Validates user input.
    - Builds the sorted list [1..n].
    - Runs binary search and records steps.
    - Streams a sequence of frames representing the algorithm.
    - Each frame is (pond_html, status_html).

    The phases for each step are:
        1. "drop"/"check": frog lands or hops to the middle.
        2. "compare": highlight left half vs right half.
        3. "decision": grey out discarded half, glow if found,
           and circle the next middle where the frog will jump next.

    If the target is not found, there is an extra "splash" phase at the end.

    The `delay` parameter controls how many seconds each phase stays on screen.
    """

    # ---------------------------
    # Validate and clamp delay
    # ---------------------------
    try:
        delay = float(delay)
    except (TypeError, ValueError):
        delay = 1.0  # default
    # Clamp delay to a reasonable range
    delay = max(0.1, min(delay, 3.0))

    # ---------------------------
    # Input validation (length)
    # ---------------------------
    try:
        n = int(n)
    except (TypeError, ValueError):
        msg = "<p>Please enter a valid integer for the number of lilies.</p>"
        # Show error in pond area, leave status empty
        yield msg, ""
        return

    if n <= 0:
        yield "<p>Please choose at least 1 lily.</p>", ""
        return

    # Keep n reasonably small so the pond is readable
    if n > 50:
        yield "<p>Please choose 50 lilies or fewer so the pond stays readable.</p>", ""
        return

    # ---------------------------
    # Input validation (target)
    # ---------------------------
    try:
        target = int(target)
    except (TypeError, ValueError):
        msg = "<p>Please enter a valid integer for the Golden Lily.</p>"
        yield msg, ""
        return

    # ---------------------------
    # Core data setup + algorithm
    # ---------------------------
    # Our sorted list is simply 1 to n
    arr = list(range(1, n + 1))

    # Run binary search and capture every step for visualization
    steps, found = binary_search_steps(arr, target)

    if not steps:
        yield "<p>No steps generated. Something went wrong.</p>", ""
        return

    # `ruled_out` keeps track of indices that are already discarded
    ruled_out = set()
    prev_mid = None

    # Process each step, streaming two or three frames
    for i, step in enumerate(steps, start=1):
        is_last_step = (i == len(steps))
        is_found_step = (found and is_last_step)

        # How far (in lily units) did we move since last middle?
        if prev_mid is None:
            dx = "0%"
        else:
            delta = step["mid"] - prev_mid
            dist = abs(delta) * 120  # visual approximation per lily
            if delta > 0:
                dx = f"-{dist}%"
            elif delta < 0:
                dx = f"{dist}%"
            else:
                dx = "0%"

        # ---------------------------
        # Phase 1: frog arrives at middle (drop or hop)
        # ---------------------------
        phase_for_check = "drop" if prev_mid is None else "check"

        pond_html = render_pond_html(
            arr,
            step,
            ruled_out=ruled_out,
            is_found_step=False,
            phase=phase_for_check,
            dx=dx,
            target=target,
            next_mid=None,
        )
        status_html = build_status_html(
            step,
            phase_for_check,
            is_found_step=False,
            target=target,
            is_not_found_final=False,
        )
        yield pond_html, status_html
        time.sleep(delay)

        # ---------------------------
        # Phase 2: compare left vs right (if not already found)
        # ---------------------------
        if step["result"] != "found":
            pond_html = render_pond_html(
                arr,
                step,
                ruled_out=ruled_out,
                is_found_step=False,
                phase="compare",
                dx="0%",
                target=target,
                next_mid=None,
            )
            status_html = build_status_html(
                step,
                "compare",
                is_found_step=False,
                target=target,
                is_not_found_final=False,
            )
            yield pond_html, status_html
            time.sleep(delay)

        # ---------------------------
        # Compute the next middle index (for outline)
        # ---------------------------
        next_mid = None
        if step["result"] == "go right":
            new_low = step["mid"] + 1
            new_high = step["high"]
        elif step["result"] == "go left":
            new_low = step["low"]
            new_high = step["mid"] - 1
        else:
            new_low = None
            new_high = None

        if new_low is not None and new_low <= new_high:
            next_mid = (new_low + new_high) // 2

        # ---------------------------
        # Update which indices are ruled out (discarded half)
        # ---------------------------
        if step["result"] == "go right":
            # All indices from low up to mid are too small
            for idx in range(step["low"], step["mid"] + 1):
                ruled_out.add(idx)
        elif step["result"] == "go left":
            # All indices from mid up to high are too large
            for idx in range(step["mid"], step["high"] + 1):
                ruled_out.add(idx)
        elif step["result"] == "found":
            # When found, we grey out all other indices
            for idx in range(len(arr)):
                if idx != step["mid"]:
                    ruled_out.add(idx)

        # ---------------------------
        # Phase 3: decision state
        #   - frog sits at current middle
        #   - discarded half is grey
        #   - if not done, circle the next middle lily (green throb)
        # ---------------------------
        pond_html = render_pond_html(
            arr,
            step,
            ruled_out=ruled_out,
            is_found_step=is_found_step,
            phase="decision",
            dx="0%",
            target=target,
            next_mid=next_mid,
        )
        status_html = build_status_html(
            step,
            "decision",
            is_found_step=is_found_step,
            target=target,
            is_not_found_final=False,
        )
        yield pond_html, status_html
        time.sleep(delay)

        prev_mid = step["mid"]

    # ---------------------------
    # Final splash if target not found
    # ---------------------------
    if not found:
        final_step = steps[-1]

        # Everything except the last middle is considered "other water"
        ruled_out_splash = set(range(len(arr)))
        ruled_out_splash.discard(final_step["mid"])

        pond_html = render_pond_html(
            arr,
            final_step,
            ruled_out=ruled_out_splash,
            is_found_step=False,
            phase="splash",
            dx="0%",
            target=target,
            next_mid=None,
        )
        status_html = build_status_html(
            final_step,
            phase="splash",
            is_found_step=False,
            target=target,
            is_not_found_final=True,
        )
        yield pond_html, status_html


# ================================================================
# 5. Gradio Interface: GUI Layout + Input/Output Wiring
# ================================================================

def make_demo():
    """
    Define and return the Gradio Blocks interface.
    This ties together:
        - Instructions
        - Code snippet
        - User inputs
        - Visualization area
        - Status text
    """
    with gr.Blocks(title="Binary Search Lily Pond") as demo:
        # Inject global CSS styles for the entire page
        gr.HTML(CSS)

        # Big game-style title at the top
        gr.HTML('<h1 class="binary-frog-title">BINARY FROG</h1>')

        # Top row: instructions on the left, code snippet on the right
        with gr.Row():
            with gr.Column(scale=2):
                gr.Markdown(
                    """
                    ### How to explore the pond

                    1. **Number of lilies (length of list)** – choose how many lily pads float on the pond.  
                       We label them `1` to `n`.
                    2. **Golden Lily (target number)** – pick which lily value you’re searching for.
                    3. Choose the **animation delay** (how long each step stays on screen).
                    4. Click **Run Binary Search**.

                    At each step, the frog:
                    - Jumps to the **middle** lily of the remaining range.
                    - Briefly **highlights the left half and right half** to compare where to go.
                    - Then **greys out** the half of the pond that is no longer needed.
                    - Circles the **next middle lily** it will jump to on the following step.

                    When the Golden Lily is found, that lily **lights up and throbs yellow**  
                    and the search stops.

                    If it isn't in the pond, the frog **jumps into the water with a splash**  
                    to show that the search failed.
                    """
                )

            with gr.Column(scale=1):
                gr.Markdown("### Binary Search Code (Python)", elem_classes=["small-heading"])
                gr.Markdown(f"```python\n{BINARY_SEARCH_CODE}\n```")

        # Section where the user can run their own searches
        gr.Markdown("### Try it on the lily pond")

        # Inputs: number of lilies, target value, and animation speed
        with gr.Row():
            length_input = gr.Number(
                value=10,
                label="Number of lilies (length of list)",
                precision=0,
            )
            target_input = gr.Number(
                value=7,
                label="Golden Lily (target number)",
                precision=0,
            )

        # Slider to control how fast the process happens
        delay_slider = gr.Slider(
            minimum=0.2,
            maximum=2.0,
            value=1.0,
            step=0.1,
            label="Animation delay (seconds per phase)",
        )

        # Button that triggers the animation
        run_button = gr.Button("Run Binary Search", elem_id="run-button")

        # Outputs: the animated pond (HTML) and the textual status explanation (HTML)
        pond_output = gr.HTML(label="Lily Pond Visualization")
        status_output = gr.HTML(label="Search Status")

        # Connect button click to the animate_visualization function
        run_button.click(
            fn=animate_visualization,
            inputs=[length_input, target_input, delay_slider],
            outputs=[pond_output, status_output],
        )

        return demo


# Only run the app if this file is the main program
if __name__ == "__main__":
    demo = make_demo()
    demo.launch()
