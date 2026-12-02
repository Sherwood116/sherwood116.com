<?php
// A page can set these variables before it includes head.php:
//   $page_title, $page_description, $page_canonical, $page_extra_head
$page_title = isset($page_title) ? $page_title : 'Scouts BSA Troop 116';
$page_description = isset($page_description) ? $page_description : 'Preparing youth in our community to become a responsible, participating citizen and leader who is guided by the Scout Oath and Law';
?>
<meta charset="utf-8">
<meta http-equiv="X-UA-Compatible" content="IE=edge,chrome=1"/>
<title><?php echo htmlspecialchars($page_title); ?></title>
<meta name="description" content="<?php echo htmlspecialchars($page_description); ?>" />
<?php if (isset($page_canonical)) { ?>
<link rel="canonical" href="<?php echo htmlspecialchars($page_canonical); ?>" />
<meta property="og:url" content="<?php echo htmlspecialchars($page_canonical); ?>" />
<?php } ?>
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Sherwood Scouts BSA Troop 116" />
<meta property="og:title" content="<?php echo htmlspecialchars($page_title); ?>" />
<meta property="og:description" content="<?php echo htmlspecialchars($page_description); ?>" />
<!--[if (lt IE 9)&(!IEMobile)]>
	<script src="../js/css3-mediaqueries.js"></script>
	<script src="../js/html5shiv.js"></script>
	<script src="../js/html5shiv-printshiv.js"></script>
<![endif]-->
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1" />
<link href="//fonts.googleapis.com/css?family=Marcellus" rel="stylesheet" />
<link href="../style.css" rel="stylesheet" />
<script src="../js/jquery-1.11.1.min.js"></script>
<script src="../js/jquery.flexnav.min.js"></script>
<?php if (isset($page_extra_head)) { echo $page_extra_head; } ?>
