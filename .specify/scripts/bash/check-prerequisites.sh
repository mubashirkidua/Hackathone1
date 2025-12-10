#!/bin/bash

# Script to check prerequisites and identify feature directory
# Outputs JSON with FEATURE_DIR and AVAILABLE_DOCS list

# Parse command-line options
REQUIRE_TASKS=false
INCLUDE_TASKS=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --require-tasks)
      REQUIRE_TASKS=true
      shift
      ;;
    --include-tasks)
      INCLUDE_TASKS=true
      shift
      ;;
    *)
      shift
      ;;
  esac
done

# For this implementation, we'll use the AI/Spec-Driven Book feature directory
FEATURE_DIR="C:/Users/fff/OneDrive/Desktop/Hackathone1/specs/0-ai-robotics-book"

# Check which documents exist
AVAILABLE_DOCS=()

if [ -f "$FEATURE_DIR/spec.md" ]; then
  AVAILABLE_DOCS+=("spec.md")
fi

if [ -f "$FEATURE_DIR/plan.md" ]; then
  AVAILABLE_DOCS+=("plan.md")
fi

if [ -f "$FEATURE_DIR/data-model.md" ]; then
  AVAILABLE_DOCS+=("data-model.md")
fi

if [ -f "$FEATURE_DIR/research.md" ]; then
  AVAILABLE_DOCS+=("research.md")
fi

if [ -f "$FEATURE_DIR/quickstart.md" ]; then
  AVAILABLE_DOCS+=("quickstart.md")
fi

if [ -d "$FEATURE_DIR/contracts" ]; then
  AVAILABLE_DOCS+=("contracts")
fi

if [ -f "$FEATURE_DIR/tasks.md" ]; then
  AVAILABLE_DOCS+=("tasks.md")
fi

if [ -d "$FEATURE_DIR/checklists" ]; then
  AVAILABLE_DOCS+=("checklists")
fi

# If --require-tasks is specified, make sure tasks.md exists
if [ "$REQUIRE_TASKS" = true ]; then
  if [ ! -f "$FEATURE_DIR/tasks.md" ]; then
    echo "Error: tasks.md not found in $FEATURE_DIR" >&2
    exit 1
  fi
fi

# Convert array to JSON format
DOCS_JSON=$(printf '%s\n' "${AVAILABLE_DOCS[@]}" | jq -R . | jq -s .)

# Prepare tasks content if --include-tasks is specified
TASKS_CONTENT=""
if [ "$INCLUDE_TASKS" = true ] && [ -f "$FEATURE_DIR/tasks.md" ]; then
  TASKS_CONTENT=$(cat "$FEATURE_DIR/tasks.md" | jq -R .)
fi

# Output the JSON
if [ -n "$TASKS_CONTENT" ]; then
  cat <<EOF
{
  "FEATURE_DIR": "$FEATURE_DIR",
  "AVAILABLE_DOCS": $DOCS_JSON,
  "TASKS_CONTENT": $TASKS_CONTENT
}
EOF
else
  cat <<EOF
{
  "FEATURE_DIR": "$FEATURE_DIR",
  "AVAILABLE_DOCS": $DOCS_JSON
}
EOF
fi