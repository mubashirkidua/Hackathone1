// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Module 1 - ROS 2',
      items: [
        'module-1/ros2-foundations',
        'module-1/rclpy-integration',
        'module-1/urdf-humanoids',
      ],
    },
    {
      type: 'category',
      label: 'Module 2 - Digital Twin',
      items: [
        'module-2/gazebo-simulations',
        'module-2/unity-digital-twins',
        'module-2/simulated-sensors',
      ],
    },
    {
      type: 'category',
      label: 'Module 3 - AI Robot Brain',
      items: [
        'module-3/isaac-sim',
        'module-3/isaac-ros',
        'module-3/nav2-path-planning',
      ],
    },
    {
      type: 'category',
      label: 'Module 4 - Vision-Language-Action',
      items: [
        'module-4/voice-to-action',
        'module-4/cognitive-planning',
        'module-4/capstone-autonomous-humanoid',
      ],
    },
  ],
};

module.exports = sidebars;