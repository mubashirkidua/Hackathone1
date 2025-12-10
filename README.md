# Hackathone1: Hackathone Project — AI/Spec Driven Book + RAG Chatbot + Robotics Modules

Welcome to the Hackathone Project!
Yeh project modern AI development, documentation automation, interactive learning, aur robotics simulation ka powerful combination hai.
Is project mein aap ek AI/Spec-driven interactive Book, RAG-based chatbot, user personalization, aur humanoid robotics simulation system create karte hain.

🚀 Project Overview
1. AI/Spec-Driven Book Creation (Docusaurus)

Full book written using Docusaurus.

Content auto-generated using Spec-Kit Plus + Claude Code.

GitHub Pages par fully deployed.

Structured modules and chapters for Physical AI & Humanoid Robotics.

2. Integrated RAG Chatbot

A fully functional RAG Chatbot using:

OpenAI Agents / ChatKit SDK

FastAPI backend

Neon Serverless PostgreSQL

Qdrant Cloud (Free Tier) vector store

Ability to:

Answer questions about book content

Answer based only on user-selected text

Provide citations & contextual responses

3. User Authentication & Personalization

Using better-auth:

Signup includes user software/hardware background questionnaire

Personalized chapter content based on user's profile

One-click:

"Personalize this Chapter"

"Translate to Urdu"

4. Physical AI & Humanoid Robotics Curriculum

Book contains 4 main modules:

Module 1: The Robotic Nervous System (ROS 2)

ROS 2 nodes, topics, services

rclpy agents → ROS controllers bridge

URDF for humanoid robots

Module 2: The Digital Twin (Gazebo & Unity)

Realistic physics: gravity, collisions

Unity human-robot interaction

LiDAR, Depth Camera, IMU simulation

Module 3: The AI-Robot Brain (NVIDIA Isaac)

NVIDIA Isaac Sim (photorealistic)

Isaac ROS VSLAM, Nav2

Bipedal locomotion planning

Module 4: Vision-Language-Action

OpenAI Whisper → Voice commands

LLM → ROS action planning

Final Capstone: Autonomous Humanoid

Hears command

Builds plan

Navigates

Detects object

Picks/manipulates it

🧰 Tech Stack
Frontend / Book

Docusaurus

React

GitHub Pages

AI + Backend

FastAPI

OpenAI Agents / ChatKit SDK

Qdrant Cloud

Neon Postgres

Whisper Speech-to-Text

rclpy (ROS 2 Python Bridge)

Robotics Tools

ROS 2

Gazebo

Unity

NVIDIA Isaac Sim

Isaac ROS

Nav2

Authentication

better-auth

⚙️ How to Run Locally
1. Clone Repo
git clone https://github.com/mubashirkidua/Hackathone1.git
cd Hackathone1

2. Install Dependencies
npm install

3. Start Development Server
npm run start

4. Build Production Version
npm run build

5. Run FastAPI Backend
uvicorn main:app --reload

🌐 Deployment
GitHub Pages

Configured using:

npm run deploy

Backend Deployment Options

Railway

Render

Fly.io

AWS Lightsail

🎯 Project Goals

AI-native book creation workflow

Real-time contextual learning using RAG

Human-centered robotics education

Fully interactive user experience

Modular, scalable code architecture

🔮 Future Enhancements

Full Urdu translation mode

Multi-agent collaboration in robotics tasks

Live robot control via web interface

Enhanced analytics for user learning patterns

🙌 Contributors

Mubashir Kidua
