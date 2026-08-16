# Detection Engineering Lab

A useful exercise is to change one variable at a time:

1. baseline case;
2. encoded variation;
3. reordered events;
4. additional benign events;
5. missing event;
6. duplicate event;
7. timestamp shift.

Measure:

- true positive behavior;
- false positive behavior;
- correlation coverage;
- risk stability;
- rule explainability.

The lab intentionally treats payload generation and detection as separate systems. This mirrors real-world engineering where telemetry producers and detections evolve independently.
