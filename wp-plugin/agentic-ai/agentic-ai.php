<?php
/**
 * Plugin Name: Agentic AI Connector
 * Description: Secure connector for Genie Rank Ai platform. Handles Agent orchestration, Elementor modification, and Rollbacks.
 * Version: 1.0.0
 * Author: Genie Rank Ai
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit; // Exit if accessed directly.
}

// Define Constants
define( 'AGENTIC_AI_VERSION', '1.0.0' );
define( 'AGENTIC_AI_PATH', plugin_dir_path( __FILE__ ) );
define( 'AGENTIC_AI_URL', plugin_dir_url( __FILE__ ) );

// Include Core Modules
require_once AGENTIC_AI_PATH . 'includes/auth-handler.php';
require_once AGENTIC_AI_PATH . 'includes/rollback-manager.php';
require_once AGENTIC_AI_PATH . 'includes/elementor-bridge.php';
require_once AGENTIC_AI_PATH . 'includes/schema-injector.php';

// Initialize Plugin
function agentic_ai_init() {
    new Agentic_AI_Auth_Handler();
    new Agentic_AI_Rollback_Manager();
    new Agentic_AI_Elementor_Bridge();
    new Agentic_AI_Schema_Injector();
}
add_action( 'plugins_loaded', 'agentic_ai_init' );
