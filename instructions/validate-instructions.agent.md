# Validate Instruction Files

## Purpose and Scope

- Validate reusable Markdown instruction files under `instructions/` against this checklist.
- Apply the checklist to one `.agent.md` file at a time.
- Report findings without changing the instruction files.

## Single Responsibility Principle

- The file should describe one focused workflow or concern.
- A title and introductory scope should make the workflow boundary clear.
- Split unrelated workflows into separate instruction files.

## Explicit Inputs and Expected Outputs

- State required or optional inputs when inputs are needed.
- State the expected output format or returned result.
- Identify source files, paths, commands, parameters, or data as inputs.

## Clear Execution Steps

- Use concise, ordered or clearly actionable steps for multi-step workflows.
- Make each step specific and achievable.
- Describe when to stop, retry, or skip a step.

## Error Handling and Constraints

- State expected failure cases and required behavior when an error occurs.
- Include constraints, prohibited actions, and boundaries.
- Do not silently substitute, guess, or continue with invalid input.

## Consistency and Ambiguity

- Avoid conflicting statements within the file.
- Avoid vague words or placeholders when the intended behavior is specific.
- Resolve contradictions and make exceptions explicit.
