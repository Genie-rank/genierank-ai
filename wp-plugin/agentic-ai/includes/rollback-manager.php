<?php
if ( ! defined( 'ABSPATH' ) ) exit;

class Agentic_AI_Rollback_Manager {
    public function __construct() {
        add_action( 'rest_api_init', [ $this, 'register_endpoints' ] );
    }

    public function register_endpoints() {
        register_rest_route( 'agentic-ai/v1', '/rollback', [
            'methods' => 'POST',
            'callback' => [ $this, 'execute_rollback' ],
            'permission_callback' => function() { return current_user_can( 'edit_posts' ); }
        ]);
    }

    /**
     * Create snapshot of a post/page before AI modifies it
     */
    public static function create_snapshot( $post_id, $type, $previous_data ) {
        $snapshot_id = uniqid('snapshot_');
        $payload = [
            'post_id'      => $post_id,
            'type'         => $type, // 'elementor_json' or 'post_content'
            'data'         => $previous_data,
            'timestamp'    => current_time('mysql')
        ];
        
        // Store in options or custom table (for now using post meta arrays)
        add_post_meta( $post_id, '_agentic_snapshot_' . $snapshot_id, $payload );
        return $snapshot_id;
    }

    public function execute_rollback( WP_REST_Request $request ) {
        $post_id = $request->get_param( 'post_id' );
        $snapshot_id = $request->get_param( 'snapshot_id' );

        $snapshot = get_post_meta( $post_id, '_agentic_snapshot_' . $snapshot_id, true );

        if ( ! $snapshot ) {
            return new WP_Error( 'not_found', 'Snapshot not found.', [ 'status' => 404 ] );
        }

        if ( $snapshot['type'] === 'elementor_json' ) {
            update_post_meta( $post_id, '_elementor_data', wp_slash( $snapshot['data'] ) );
            // Clear Elementor Cache
            if ( class_exists('\Elementor\Plugin') ) {
                \Elementor\Plugin::$instance->files_manager->clear_cache();
            }
        } else {
            wp_update_post( [
                'ID' => $post_id,
                'post_content' => $snapshot['data']
            ] );
        }

        return rest_ensure_response( [ 'status' => 'success', 'message' => 'Rollback complete' ] );
    }
}
