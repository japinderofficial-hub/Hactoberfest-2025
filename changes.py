<?php
/**
 * The header for our theme
 *
 * This file handles everything from <head> to <div id="content">.
 * Includes meta tags, styles, scripts, header image, and navigation.
 *
 * Enhancements made:
 * - Added Dark Mode toggle button for better UX
 * - Improved inline documentation for readability
 *
 * @link https://developer.wordpress.org/themes/basics/template-files/#template-partials
 *
 * @package PortfolioX
 */
?>
<!doctype html>
<html <?php language_attributes(); ?>>
<head>
	<meta charset="<?php bloginfo( 'charset' ); ?>">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<link rel="profile" href="https://gmpg.org/xfn/11">

	<?php wp_head(); ?>
</head>

<body <?php body_class(); ?>>
<?php wp_body_open(); ?>

<div id="page" class="site">
	<a class="skip-link screen-reader-text" href="#primary">
		<?php esc_html_e( 'Skip to content', 'portfoliox' ); ?>
	</a>

	<!-- ================= Header Section ================= -->
	<header id="masthead" class="site-header px-hstyle1">
		
		<!-- Display custom header image if set -->
		<?php if ( has_header_image() ) : ?>
			<div class="header-img"> 
				<?php the_header_image_tag(); ?>
			</div>
		<?php endif; ?>

		<!-- Choose header style based on theme setting -->
		<?php
		$portfoliox_main_menu_style = get_theme_mod( 'portfoliox_main_menu_style', 'style1' );
		if ( $portfoliox_main_menu_style == 'style1' ) {
			do_action( 'portfoliox_header_style_one' );
		} else {
			do_action( 'portfoliox_header_style_two' );
		}
		?>

		<!-- Dark Mode Toggle Button -->
		<button id="dark-mode-toggle" aria-label="Toggle Dark Mode" style="position:absolute; top:15px; right:20px; padding:8px 12px; border:none; border-radius:4px; background:#333; color:#fff; cursor:pointer;">
			🌙 Dark Mode
		</button>

		<script>
			// Simple JS to toggle dark mode class on body
			document.addEventListener('DOMContentLoaded', function() {
				const toggle = document.getElementById('dark-mode-toggle');
				toggle.addEventListener('click', () => {
					document.body.classList.toggle('dark-mode');
					toggle.textContent = document.body.classList.contains('dark-mode') ? '☀️ Light Mode' : '🌙 Dark Mode';
				});
			});
		</script>

		<style>
			/* Simple Dark Mode Styling */
			body.dark-mode {
				background-color: #121212;
				color: #e0e0e0;
			}
			body.dark-mode a {
				color: #bb86fc;
			}
			body.dark-mode header {
				background-color: #1f1f1f;
			}
		</style>

	</header><!-- #masthead -->

	<!-- Show profile intro only on homepage or front page -->
	<?php 
	if ( is_home() || is_front_page() ) {
		do_action( 'portfoliox_profile_intro' );
	}
	?>
