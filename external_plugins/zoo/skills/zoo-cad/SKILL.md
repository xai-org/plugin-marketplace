---
name: zoo-cad
description: Build, edit, measure, or preview parametric CAD models when the user selects Zoo, supplies a Zoo KCL project, or continues work on a Zoo model.
---

# Zoo CAD

## Build the geometry

- Follow the user's choice of tools and deliverables. For a new Zoo model,
  write editable KCL with named dimensions and explicit units. For an edit,
  start from the existing source and preserve its parameters and imports.
- For a public Aquarium design, find it with `search_kcl_samples` and pass the
  result's `name` to `get_kcl_sample` to read the original project files.
- If a missing dimension affects the fit or an exact measurement, ask for it.
  Identify any assumptions used for a conceptual model.
- For an unfamiliar feature, use `lookup_kcl_docs` and try a small KCL example.
  For instance, test a loft between two profiles before building a full curved
  shell.

## Run and inspect the model

- Use `evaluate_kcl` with `kcl_code` for self-contained KCL. For a project
  with file imports, use `kcl_path` only if the server can read the project.
  The hosted server cannot read local paths. If you cannot run the project,
  say which parts remain unverified.
- Request the needed views and measurements in the same call. For an
  isometric preview, pass `snapshot_request={}`. To check overall dimensions,
  add `physical_properties_request={"properties":["bounding_box"]}`. For a
  model already loaded in a modeling session, call `snapshot` with its
  `session_id`.
- Check execution and each requested output separately. Use diagnostics to
  correct KCL errors. A failed image or export can leave valid geometry.
  Use the final revision for any measurements or previews you report.

## Deliver the result

Provide the editable KCL for a model you create or change. Inline execution
doesn't save a file. Attach the source when possible or include it in the
response, preserving relative paths for multi-file projects.

Show the Zoo snapshot for a CAD view. If the preview cannot show a requested
effect such as realistic reflections, explain the limitation before changing
workflows. If the user wants a separate render, use an export of the verified
model and identify which outputs came from Zoo. Respect any Zoo-only constraint.
