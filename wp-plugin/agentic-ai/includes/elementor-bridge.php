<?php
if ( ! defined( 'ABSPATH' ) ) exit;

class Agentic_AI_Elementor_Bridge {
    public function __construct() {
        // Register custom endpoints for AI manipulation
        add_action( 'rest_api_init', [ $this, 'register_endpoints' ] );
    }

    public function register_endpoints() {
        register_rest_route( 'agentic-ai/v1', '/elementor/patch', [
            'methods' => 'POST',
            'callback' => [ $this, 'handle_elementor_patch' ],
            'permission_callback' => function() { return current_user_can( 'edit_posts' ); }
        ]);
        
        register_rest_route( 'agentic-ai/v1', '/elementor/get', [
            'methods' => 'GET',
            'callback' => [ $this, 'get_elementor_tree' ],
            'permission_callback' => function() { return current_user_can( 'edit_posts' ); }
        ]);
    }

    public function get_elementor_tree( WP_REST_Request $request ) {
        $post_id = $request->get_param( 'post_id' );
        $elementor_data = get_post_meta( $post_id, '_elementor_data', true );

        if ( ! $elementor_data ) {
            return new WP_Error( 'not_found', 'No Elementor data found for this post.', [ 'status' => 404 ] );
        }

        return rest_ensure_response( [
            'post_id' => $post_id,
            'elementor_json' => json_decode( $elementor_data, true )
        ] );
    }

    public function handle_elementor_patch( WP_REST_Request $request ) {
        $post_id = $request->get_param( 'post_id' );
        $new_json_tree = $request->get_param( 'elementor_json' );
        
        $previous_data = get_post_meta( $post_id, '_elementor_data', true );

        if ( ! $previous_data ) {
             return new WP_Error( 'not_found', 'Target post is not built with Elementor.', [ 'status' => 404 ] );
        }

        // Create Safety Snapshot First
        $snapshot_id = Agentic_AI_Rollback_Manager::create_snapshot( $post_id, 'elementor_json', $previous_data );

        // Validate JSON tree structure safety
        if ( ! is_array( $new_json_tree ) ) {
            return new WP_Error( 'invalid_data', 'Invalid Elementor JSON Payload.', [ 'status' => 400 ] );
        }

        // Apply Patch
        update_post_meta( $post_id, '_elementor_data', wp_slash( json_encode( $new_json_tree ) ) );
        
        // Clear Elementor Post Cache
        if ( class_exists('\Elementor\Plugin') ) {
            \Elementor\Plugin::$instance->files_manager->clear_cache();
        }

        return rest_ensure_response( [
            'status' => 'success',
            'message' => 'Elementor Tree structure dynamically patched.',
            'snapshot_id' => $snapshot_id
        ] );
    }
}
