"""
Narration script broken into scene-aligned segments.
Each segment has:
  - id: unique filename stem
  - scene: scene number (1..6)
  - spoken: text sent to TTS (written for natural pronunciation)
  - caption: clean text for SRT/VTT subtitles
  - pause_after: silence in seconds appended after the segment
"""

SEGMENTS = [
    # ------------------------------------------------------------------
    # SCENE 1: The Hook (0:00 - 0:35)
    # ------------------------------------------------------------------
    {
        "id": "s01_01",
        "scene": 1,
        "spoken": "Imagine standing at a single point on a smooth, curved landscape.",
        "caption": "Imagine standing at a single point on a smooth, curved landscape.",
        "pause_after": 0.6,
    },
    {
        "id": "s01_02",
        "scene": 1,
        "spoken": "If you stood at this point on a landscape, and wanted to move uphill as quickly as possible, how would you know which direction to choose?",
        "caption": "If you wanted to move uphill as quickly as possible, how would you know which direction to choose?",
        "pause_after": 0.7,
    },
    {
        "id": "s01_03",
        "scene": 1,
        "spoken": "From here, infinitely many paths branch outward. Some climb gently, some stay level, and one climbs steeper than all the rest.",
        "caption": "Infinitely many paths branch outward—some gentle, some level, and one steeper than all the rest.",
        "pause_after": 0.6,
    },
    {
        "id": "s01_04",
        "scene": 1,
        "spoken": "The tool that finds that exact direction is called the gradient.",
        "caption": "The tool that finds that exact direction is called the gradient.",
        "pause_after": 1.0,
    },

    # ------------------------------------------------------------------
    # SCENE 2: What are we looking at? (0:35 - 1:15)
    # ------------------------------------------------------------------
    {
        "id": "s02_01",
        "scene": 2,
        "spoken": "To see how it works, let us study a clean, concrete surface: f of x, y equals x squared plus y squared, divided by two.",
        "caption": "Consider the scalar function: f(x, y) = (x² + y²) / 2.",
        "pause_after": 0.5,
    },
    {
        "id": "s02_02",
        "scene": 2,
        "spoken": "This is a scalar function of two variables. You pick an input pair, x and y, on the flat ground plane, and the function assigns a single height, z, above it.",
        "caption": "Each input pair (x, y) on the ground plane produces one height z on the surface.",
        "pause_after": 0.5,
    },
    {
        "id": "s02_03",
        "scene": 2,
        "spoken": "Let us focus on one specific location: the point P at one, comma, one.",
        "caption": "Let us focus on the point P = (1, 1).",
        "pause_after": 0.4,
    },
    {
        "id": "s02_04",
        "scene": 2,
        "spoken": "Substituting x equals one and y equals one gives a height of one squared plus one squared over two, which equals one. So on the surface, our point sits at height z equals one.",
        "caption": "At P = (1, 1), the height is f(1, 1) = (1² + 1²) / 2 = 1.",
        "pause_after": 0.8,
    },

    # ------------------------------------------------------------------
    # SCENE 3: The landscape has different slopes (1:15 - 2:00)
    # ------------------------------------------------------------------
    {
        "id": "s03_01",
        "scene": 3,
        "spoken": "At the point one, one, the surface slopes upward, but how steep is it? To measure slope in two dimensions, we can slice the landscape one direction at a time.",
        "caption": "To measure slope in two dimensions, we slice the landscape one direction at a time.",
        "pause_after": 0.5,
    },
    {
        "id": "s03_02",
        "scene": 3,
        "spoken": "First, hold y fixed at one and move only along x. Along this cross-section, the partial derivative with respect to x is simply x. At x equals one, that slope is one.",
        "caption": "Hold y fixed and move along x: ∂f/∂x = x. At (1, 1), the x-slope is 1.",
        "pause_after": 0.5,
    },
    {
        "id": "s03_03",
        "scene": 3,
        "spoken": "Next, hold x fixed at one and move only along y. The partial derivative with respect to y is y. At y equals one, this slope is also one.",
        "caption": "Hold x fixed and move along y: ∂f/∂y = y. At (1, 1), the y-slope is also 1.",
        "pause_after": 0.5,
    },
    {
        "id": "s03_04",
        "scene": 3,
        "spoken": "Each partial derivative captures the rate of change along a single axis. When we pack both partial derivatives into one column vector, we form the gradient, written nabla f.",
        "caption": "Packing both partial derivatives into one vector forms the gradient, ∇f.",
        "pause_after": 0.5,
    },
    {
        "id": "s03_05",
        "scene": 3,
        "spoken": "At P equals one, one, the gradient vector is one, one.",
        "caption": "At P = (1, 1), the gradient vector is ∇f(1, 1) = [1, 1]ᵀ.",
        "pause_after": 0.8,
    },

    # ------------------------------------------------------------------
    # SCENE 4: Why the gradient points uphill (2:00 - 2:55)
    # ------------------------------------------------------------------
    {
        "id": "s04_01",
        "scene": 4,
        "spoken": "But why does this vector point in the steepest uphill direction? To see the answer clearly, let us look straight down from above and draw contour lines.",
        "caption": "Looking straight down, we can represent the surface using contour lines.",
        "pause_after": 0.5,
    },
    {
        "id": "s04_02",
        "scene": 4,
        "spoken": "Each contour connects points of equal height. For x squared plus y squared over two, those level curves are concentric circles.",
        "caption": "Each contour connects points of equal height—here, concentric circles.",
        "pause_after": 0.5,
    },
    {
        "id": "s04_03",
        "scene": 4,
        "spoken": "Here is our point P at one, one, sitting on the contour of height one. Now watch what happens when we draw the gradient vector one, one.",
        "caption": "At P = (1, 1), the gradient vector [1, 1]ᵀ points radially outward.",
        "pause_after": 0.5,
    },
    {
        "id": "s04_04",
        "scene": 4,
        "spoken": "Notice the geometry: the gradient is perpendicular to the contour line at P. Moving tangent to the circle keeps your height constant, so the rate of change is zero.",
        "caption": "The gradient is perpendicular to the contour. Moving along the contour gives zero height change.",
        "pause_after": 0.5,
    },
    {
        "id": "s04_05",
        "scene": 4,
        "spoken": "To gain height as fast as possible, you must cross the contour lines at a right angle. The gradient points directly toward higher contours, while the negative gradient points downhill.",
        "caption": "Crossing contours at a right angle changes height fastest: +∇f points uphill, −∇f points downhill.",
        "pause_after": 0.8,
    },

    # ------------------------------------------------------------------
    # SCENE 5: Test different directions (2:55 - 4:10)
    # ------------------------------------------------------------------
    {
        "id": "s05_01",
        "scene": 5,
        "spoken": "Let us test this with numbers. Suppose we want to measure the exact slope along any chosen unit direction from P equals one, one.",
        "caption": "Let us test this numerically by measuring the slope along two unit directions from P = (1, 1).",
        "pause_after": 0.5,
    },
    {
        "id": "s05_02",
        "scene": 5,
        "spoken": "First, take the unit vector u in the direction of the gradient: one over the square root of two, times the vector one, one.",
        "caption": "First, take the gradient's unit direction: u = (1/√2)[1, 1]ᵀ.",
        "pause_after": 0.4,
    },
    {
        "id": "s05_03",
        "scene": 5,
        "spoken": "The directional derivative along u is the dot product of the gradient with u. One times one over root two, plus one times one over root two, equals the square root of two, about one point four one four.",
        "caption": "Directional derivative: D_u f(1,1) = ∇f(1,1) · u = √2 ≈ 1.414.",
        "pause_after": 0.5,
    },
    {
        "id": "s05_04",
        "scene": 5,
        "spoken": "Now compare that with a different unit direction: v equals one, zero, pointing purely along the x-axis.",
        "caption": "Compare with another unit direction: v = [1, 0]ᵀ along the x-axis.",
        "pause_after": 0.4,
    },
    {
        "id": "s05_05",
        "scene": 5,
        "spoken": "Taking the dot product of the gradient one, one with v equals one, zero gives a directional derivative of just one.",
        "caption": "Here, D_v f(1,1) = ∇f(1,1) · v = 1.",
        "pause_after": 0.5,
    },
    {
        "id": "s05_06",
        "scene": 5,
        "spoken": "Why is u steeper than v? Because the dot product equals the length of the gradient, times the cosine of the angle between them.",
        "caption": "The dot product equals ||∇f|| · cos(θ), where θ is the angle from the gradient.",
        "pause_after": 0.4,
    },
    {
        "id": "s05_07",
        "scene": 5,
        "spoken": "Cosine reaches its maximum value of one only when the angle is zero—meaning your direction aligns perfectly with the gradient. And that maximum slope is the gradient's own magnitude, the square root of two.",
        "caption": "When aligned with ∇f (θ = 0), cos(θ) = 1, giving the maximum slope ||∇f(1,1)|| = √2.",
        "pause_after": 0.8,
    },

    # ------------------------------------------------------------------
    # SCENE 6: Conclusion and credits (4:10 - 4:45)
    # ------------------------------------------------------------------
    {
        "id": "s06_01",
        "scene": 6,
        "spoken": "Let us step back and summarize what we discovered.",
        "caption": "Let us summarize what we discovered.",
        "pause_after": 0.4,
    },
    {
        "id": "s06_02",
        "scene": 6,
        "spoken": "First, the gradient combines a function's partial derivatives into a single vector.",
        "caption": "1. The gradient combines partial derivatives into a single vector.",
        "pause_after": 0.4,
    },
    {
        "id": "s06_03",
        "scene": 6,
        "spoken": "Second, it always points perpendicular to the contours, in the direction of steepest increase.",
        "caption": "2. It points in the direction of steepest increase, perpendicular to contours.",
        "pause_after": 0.4,
    },
    {
        "id": "s06_04",
        "scene": 6,
        "spoken": "And third, its magnitude equals the maximum directional derivative at that point. That is how mathematics finds the steepest way up.",
        "caption": "3. Its magnitude is the maximum directional derivative at that point.",
        "pause_after": 1.2,
    },
]
