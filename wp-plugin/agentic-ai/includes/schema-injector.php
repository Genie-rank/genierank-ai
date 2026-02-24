<?php
if ( ! defined( 'ABSPATH' ) ) exit;

class Agentic_AI_Schema_Injector {
    public function __construct() {
        add_action( 'wp_head', [ $this, 'inject_dynamic_schema' ], 99 );
        add_action( 'rest_api_init', [ $this, 'register_endpoints' ] );
    }

    public function register_endpoints() {
        register_rest_route( 'agentic-ai/v1', '/schema/update', [
            'methods' => 'POST',
            'callback' => [ $this, 'handle_schema_update' ],
            'permission_callback' => function() { return current_user_can( 'edit_posts' ); }
        ]);
        
        register_rest_route( 'agentic-ai/v1', '/meta/update', [
            'methods' => 'POST',
            'callback' => [ $this, 'handle_meta_update' ],
            'permission_callback' => function() { return current_user_can( 'edit_posts' ); }
        ]);
    }

    public function handle_schema_update( WP_REST_Request $request ) {
        $post_id = $request->get_param( 'post_id' );
        $schema_json = $request->get_param( 'schema' ); // e.g., FAQPage, Article JSON
        
        $prev_schema = get_post_meta( $post_id, '_agentic_schema', true );
        Agentic_AI_Rollback_Manager::create_snapshot( $post_id, 'schema_meta', $prev_schema );

        update_post_meta( $post_id, '_agentic_schema', wp_slash( $schema_json ) );
        return rest_ensure_response( [ 'status' => 'success' ] );
    }
    
    public function handle_meta_update( WP_REST_Request $request ) {
        $post_id = $request->get_param( 'post_id' );
        $title = $request->get_param( 'title' );
        $description = $request->get_param( 'description' );
        
        // This targets standard post meta but usually interacts with Yoast/RankMath keys based on detection
        // For MVP we set neutral meta tags
        update_post_meta( $post_id, '_agentic_title', sanitize_text_field( $title ) );
        update_post_meta( $post_id, '_agentic_description', sanitize_text_field( $description ) );
        
        return rest_ensure_response( [ 'status' => 'success' ] );
    }

    public function inject_dynamic_schema() {
        if ( is_singular() ) {
            $post_id = get_the_ID();
            
            // Output AI Injected Meta Tags
            $title = get_post_meta( $post_id, '_agentic_title', true );
            $description = get_post_meta( $post_id, '_agentic_description', true );
            
            if ( $title ) echo '<title>' . esc_html( $title ) . '</title>' . "\n";
            if ( $description ) echo '<meta name="description" content="' . esc_attr( $description ) . '">' . "\n";
            
            // Output AI Injected Schema JSON-LD
            $schema = get_post_meta( $post_id, '_agentic_schema', true );
            if ( ! empty( $schema ) ) {
                echo '<script type="application/ld+json">' . wp_unslash( $schema ) . '</script>' . "\n";
            }
        }
    }
}
