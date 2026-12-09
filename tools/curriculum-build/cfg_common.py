# Direction change: no lecture recording. Narration is generated from a clone of the instructor's voice and refined.
for _n, _t in {
    6681: "Generate the narration with the instructor's cloned voice.",
    6683: "Refine the generated narration for pronunciation, pacing and emphasis.",
    6701: "The voice engine and AI visual tools are specified in the platform document (file 11, section 3).",
    9519: "The instructor's cloned voice.",
    9521: "Narration refinement and audio processing.",
    13668: "Generate narration with the instructor's cloned voice and refine it.",
    9537: "The voice engine and AI visual tools are specified in the platform document (file 11, section 3).",
    14816: "2. Generate narration with the instructor's cloned voice and refine it.",
    14818: "4. Capture scripted terminal and server demonstrations.",
}.items():
    RAW[_n - 1] = _t
