---
name: Real-time audio guidelines
description: Design, precision, and real-time rules for reusable DSP code and audio callbacks.
applyTo: "**/*.{c,cc,cpp,cxx,h,hh,hpp,hxx}"
---

# Real-time audio guidelines

## Reusable DSP code

- Keep reusable DSP independent of plugins and GUIs. Do not reference plugins, vendors, preset formats, host mappings, or parity targets in its source or comments.
- Keep product-specific defaults and tuning in the code that uses the DSP; pass them in as generic parameters.
- Keep it lean and suitable for embedded use. Pay close attention to CPU cost, memory use, and predictable execution.
- Build small, reusable algorithmic building blocks where they have clear value. Keep interfaces focused.
- Keep implementations in source files; explicitly instantiate template implementations for supported types when needed.
- Make algorithm choices deliberately. Research relevant alternatives and document the rationale and sources for consequential choices (for example, biquad form, numerical behavior, or stability).

## Real-time processing

- Do not allocate or free dynamic memory in real-time processing. Avoid memory reallocation whenever practical.
- Do not use locks, blocking synchronization, logging, file I/O, or GUI calls in real-time processing.
- Do not reallocate audio buffers while the audio callback can observe them.
- Do not print, write to standard output, or leave debug code in audio-processing paths.
- Do not use recursion. Keep behavior deterministic and bounded in execution time and memory use.
- Do not use the `%` operator in processing code. Choose an alternative that preserves correctness for the supported inputs.
- Calculate and update values that can be prepared ahead of time in update functions instead of recalculating them repeatedly during real-time processing.

## Block processing

- Use a block-processing interface for reusable audio objects. Order hot loops to match memory layout and state dependencies. For planar audio, iterate channels outside contiguous samples; put filter or stage setup outside the sample loop where practical.
- Dispatch on filter topology, bypass, and other run-invariant state before entering a per-sample loop. Have the producer pass known transition boundaries or sample counts; do not scan per-sample control data to rediscover them. Split ramp, steady-state, and ring-buffer wrap runs at their known boundaries, and keep only sample-dependent work in the inner loops.

## Sample rate and precision

- Do not assume the sample rate is fixed. Use 48 kHz as the default when a standalone default is needed, and update all relevant and derived values when the sample rate changes.
- Prefer `std::uint32_t` for bounded counts, lengths, and indices when its range is sufficient. Use the type required by an API or a wider type when the supported range requires it.
- Use the algorithm's `Scalar` type for floating-point data and calculations, including coefficient design, helper functions, and intermediate values. Do not hard-code `double` inside reusable algorithms; use `float` for standalone constants when no scalar type is available. Explicit instantiations and wrappers select the concrete precision.
