#!/bin/bash

# Setup script for planning workflow
# Outputs JSON with feature spec path, implementation plan path, specs directory, and branch

# For this implementation, since we're working with the AI/Spec-Driven Book + RAG Robotics System
# we'll output the appropriate paths

# Check if the system feature directory already exists, if not create it
if [ ! -d "C:/Users/fff/OneDrive/Desktop/Hackathone1/specs/0-ai-robotics-book" ]; then
  mkdir -p "C:/Users/fff/OneDrive/Desktop/Hackathone1/specs/0-ai-robotics-book"
  mkdir -p "C:/Users/fff/OneDrive/Desktop/Hackathone1/specs/0-ai-robotics-book/checklists"
  # Create a placeholder spec file
  echo "# System-level specification for AI/Spec-Driven Book + RAG Robotics System" > "C:/Users/fff/OneDrive/Desktop/Hackathone1/specs/0-ai-robotics-book/spec.md"
fi

cat <<EOF
{
  "FEATURE_SPEC": "C:/Users/fff/OneDrive/Desktop/Hackathone1/specs/0-ai-robotics-book/spec.md",
  "IMPL_PLAN": "C:/Users/fff/OneDrive/Desktop/Hackathone1/specs/0-ai-robotics-book/plan.md",
  "SPECS_DIR": "C:/Users/fff/OneDrive/Desktop/Hackathone1/specs",
  "BRANCH": "0-ai-robotics-book"
}
EOF