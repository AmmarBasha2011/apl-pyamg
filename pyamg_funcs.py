"""مولّد تلقائياً — مكتبة pyamg لـ APL.

الحلولات متعددة الشبكات الجبرية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyamg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYAMG_FUNCS = {
    "شبكات_اجريجاتيون_اجريجات_بالانسيد_لويد_اجريجاتيون": "pyamg.aggregation.aggregate.balanced_lloyd_aggregation",
    "شبكات_اجريجاتيون_اجريجات_بيرويس_اجريجاتيون": "pyamg.aggregation.aggregate.pairwise_aggregation",
    "شبكات_اجريجاتيون_اجريجات_ستاندارد_اجريجاتيون": "pyamg.aggregation.aggregate.standard_aggregation",
    "شبكات_اجريجاتيون_اجريجات_لويد_اجريجاتيون": "pyamg.aggregation.aggregate.lloyd_aggregation",
    "شبكات_اجريجاتيون_اجريجات_ميتيس_اجريجاتيون": "pyamg.aggregation.aggregate.metis_aggregation",
    "شبكات_اجريجاتيون_اجريجات_نيف_اجريجاتيون": "pyamg.aggregation.aggregate.naive_aggregation",
    "شبكات_اجريجاتيون_اجريجاتيون_سموثيد_اجريجاتيون_سولفير": "pyamg.aggregation.aggregation.smoothed_aggregation_solver",
    "شبكات_اجريجاتيون_ادابتيف_ادابتيف_سا_سولفير": "pyamg.aggregation.adaptive.adaptive_sa_solver",
    "شبكات_اجريجاتيون_ادابتيف_جينيرال_سيتوب_ستاج": "pyamg.aggregation.adaptive.general_setup_stage",
    "شبكات_اجريجاتيون_ادابتيف_ونباك_ارج": "pyamg.aggregation.adaptive.unpack_arg",
    "شبكات_اجريجاتيون_ادابتيف_يليمينات_لوكال_كانديداتيس": "pyamg.aggregation.adaptive.eliminate_local_candidates",
    "شبكات_اجريجاتيون_ادابتيف_ينيتيال_سيتوب_ستاج": "pyamg.aggregation.adaptive.initial_setup_stage",
    "شبكات_اجريجاتيون_بيرويس_بيرويس_سولفير": "pyamg.aggregation.pairwise.pairwise_solver",
    "شبكات_اجريجاتيون_تينتاتيف_فيت_كانديداتيس": "pyamg.aggregation.tentative.fit_candidates",
    "شبكات_اجريجاتيون_روتنود_روتنود_سولفير": "pyamg.aggregation.rootnode.rootnode_solver",
    "شبكات_اجريجاتيون_سموث_ابلي_جيفينس": "pyamg.aggregation.smooth.apply_givens",
    "شبكات_اجريجاتيون_سموث_جاكوبي_برولونجاتيون_سموثير": "pyamg.aggregation.smooth.jacobi_prolongation_smoother",
    "شبكات_اجريجاتيون_سموث_جمريس_برولونجاتيون_سموثينج": "pyamg.aggregation.smooth.gmres_prolongation_smoothing",
    "شبكات_اجريجاتيون_سموث_ريتشاردسون_برولونجاتيون_سموثير": "pyamg.aggregation.smooth.richardson_prolongation_smoother",
    "شبكات_اجريجاتيون_سموث_ساتيسفي_كونسترينتس": "pyamg.aggregation.smooth.satisfy_constraints",
    "شبكات_اجريجاتيون_سموث_كج_برولونجاتيون_سموثينج": "pyamg.aggregation.smooth.cg_prolongation_smoothing",
    "شبكات_اجريجاتيون_سموث_كجنر_برولونجاتيون_سموثينج": "pyamg.aggregation.smooth.cgnr_prolongation_smoothing",
    "شبكات_اجريجاتيون_سموث_ينيرجي_برولونجاتيون_سموثير": "pyamg.aggregation.smooth.energy_prolongation_smoother",
    "شبكات_بلاكبوكس_سولف": "pyamg.blackbox.solve",
    "شبكات_بلاكبوكس_سولفير": "pyamg.blackbox.solver",
    "شبكات_بلاكبوكس_سولفير_كونفيجوراتيون": "pyamg.blackbox.solver_configuration",
    "شبكات_بلاكبوكس_ماك_كسر": "pyamg.blackbox.make_csr",
    "شبكات_جاليري_ادفيكتيون_ادفيكتيون_2_د": "pyamg.gallery.advection.advection_2d",
    "شبكات_جاليري_ديفوسيون_ديفوسيون_ستينسيل_2_د": "pyamg.gallery.diffusion.diffusion_stencil_2d",
    "شبكات_جاليري_ديفوسيون_ديفوسيون_ستينسيل_3_د": "pyamg.gallery.diffusion.diffusion_stencil_3d",
    "شبكات_جاليري_ستينسيل_ستينسيل_جريد": "pyamg.gallery.stencil.stencil_grid",
    "شبكات_جاليري_عشوائي_سبارس_سبراند": "pyamg.gallery.random_sparse.sprand",
    "شبكات_جاليري_فيم_ابليبك": "pyamg.gallery.fem.applybc",
    "شبكات_جاليري_فيم_تشيك_ميش": "pyamg.gallery.fem.check_mesh",
    "شبكات_جاليري_فيم_جرادجرادفورم": "pyamg.gallery.fem.gradgradform",
    "شبكات_جاليري_فيم_جينيرات_كوادراتيك": "pyamg.gallery.fem.generate_quadratic",
    "شبكات_جاليري_فيم_دياميتير": "pyamg.gallery.fem.diameter",
    "شبكات_جاليري_فيم_ديفورم": "pyamg.gallery.fem.divform",
    "شبكات_جاليري_فيم_ريفين_2_دتري": "pyamg.gallery.fem.refine2dtri",
    "شبكات_جاليري_فيم_ستوكيس": "pyamg.gallery.fem.stokes",
    "شبكات_جاليري_فيم_ل_2_نورم": "pyamg.gallery.fem.l2norm",
    "شبكات_جاليري_فيم_موديل": "pyamg.gallery.fem.model",
    "شبكات_جاليري_فيم_ميش": "pyamg.gallery.fem.Mesh",
    "شبكات_جاليري_فيم_ميش_جينيرات_كوادراتيك": "pyamg.gallery.fem.Mesh.generate_quadratic",
    "شبكات_جاليري_فيم_ميش_ريفين": "pyamg.gallery.fem.Mesh.refine",
    "شبكات_جاليري_فيم_ميش_سموث": "pyamg.gallery.fem.Mesh.smooth",
    "شبكات_جاليري_لابلاسيان_بويسون": "pyamg.gallery.laplacian.poisson",
    "شبكات_جاليري_لابلاسيان_جاوج_لابلاسيان": "pyamg.gallery.laplacian.gauge_laplacian",
    "شبكات_جاليري_ميش_ريجولار_تريانجل_ميش": "pyamg.gallery.mesh.regular_triangle_mesh",
    "شبكات_جاليري_يكسامبل_حمّل_يكسامبل": "pyamg.gallery.example.load_example",
    "شبكات_جاليري_يلاستيسيتي_ب_12_د_لوكال": "pyamg.gallery.elasticity.p12d_local",
    "شبكات_جاليري_يلاستيسيتي_ب_13_د_لوكال": "pyamg.gallery.elasticity.p13d_local",
    "شبكات_جاليري_يلاستيسيتي_ق_12_د": "pyamg.gallery.elasticity.q12d",
    "شبكات_جاليري_يلاستيسيتي_ق_12_د_لوكال": "pyamg.gallery.elasticity.q12d_local",
    "شبكات_جاليري_يلاستيسيتي_لينير_يلاستيسيتي": "pyamg.gallery.elasticity.linear_elasticity",
    "شبكات_جاليري_يلاستيسيتي_لينير_يلاستيسيتي_ب_1": "pyamg.gallery.elasticity.linear_elasticity_p1",
    "شبكات_جراف_اسجراف": "pyamg.graph.asgraph",
    "شبكات_جراف_بالانسيد_لويد_كلوستير": "pyamg.graph.balanced_lloyd_cluster",
    "شبكات_جراف_بريدث_أول_سيرتش": "pyamg.graph.breadth_first_search",
    "شبكات_جراف_بسيودو_بيريفيرال_نود": "pyamg.graph.pseudo_peripheral_node",
    "شبكات_جراف_بيلمان_فورد": "pyamg.graph.bellman_ford",
    "شبكات_جراف_ريف_بيلمان_فورد_بالانسيد_ريفيرينك": "pyamg.graph_ref.bellman_ford_balanced_reference",
    "شبكات_جراف_ريف_بيلمان_فورد_ريفيرينك": "pyamg.graph_ref.bellman_ford_reference",
    "شبكات_جراف_فيرتيكس_كولورينج": "pyamg.graph.vertex_coloring",
    "شبكات_جراف_كمينسب_سيد": "pyamg.graph.kmeanspp_seed",
    "شبكات_جراف_كونيكتيد_كومبونينتس": "pyamg.graph.connected_components",
    "شبكات_جراف_لويد_كلوستير": "pyamg.graph.lloyd_cluster",
    "شبكات_جراف_ماكسيمال_ينديبيندينت_ضبط": "pyamg.graph.maximal_independent_set",
    "شبكات_جراف_متماثل_ركم": "pyamg.graph.symmetric_rcm",
    "شبكات_جراف_ميتيس_قسّم": "pyamg.graph.metis_partition",
    "شبكات_ريلاكساتيون_تشيبيشيف_تشيبيشيف_كثير_حدود_كويفيسينتس": "pyamg.relaxation.chebyshev.chebyshev_polynomial_coefficients",
    "شبكات_ريلاكساتيون_تشيبيشيف_ملس_كثير_حدود_كويفيسينتس": "pyamg.relaxation.chebyshev.mls_polynomial_coefficients",
    "شبكات_ريلاكساتيون_ريلاكساتيون_بلوك_جاكوبي": "pyamg.relaxation.relaxation.block_jacobi",
    "شبكات_ريلاكساتيون_ريلاكساتيون_بلوك_جاوس_سيديل": "pyamg.relaxation.relaxation.block_gauss_seidel",
    "شبكات_ريلاكساتيون_ريلاكساتيون_جاكوبي": "pyamg.relaxation.relaxation.jacobi",
    "شبكات_ريلاكساتيون_ريلاكساتيون_جاكوبي_ني": "pyamg.relaxation.relaxation.jacobi_ne",
    "شبكات_ريلاكساتيون_ريلاكساتيون_جاكوبي_ينديكسيد": "pyamg.relaxation.relaxation.jacobi_indexed",
    "شبكات_ريلاكساتيون_ريلاكساتيون_جاوس_سيديل": "pyamg.relaxation.relaxation.gauss_seidel",
    "شبكات_ريلاكساتيون_ريلاكساتيون_جاوس_سيديل_نر": "pyamg.relaxation.relaxation.gauss_seidel_nr",
    "شبكات_ريلاكساتيون_ريلاكساتيون_جاوس_سيديل_ني": "pyamg.relaxation.relaxation.gauss_seidel_ne",
    "شبكات_ريلاكساتيون_ريلاكساتيون_جاوس_سيديل_ينديكسيد": "pyamg.relaxation.relaxation.gauss_seidel_indexed",
    "شبكات_ريلاكساتيون_ريلاكساتيون_ستشوارز": "pyamg.relaxation.relaxation.schwarz",
    "شبكات_ريلاكساتيون_ريلاكساتيون_ستشوارز_باراميتيرس": "pyamg.relaxation.relaxation.schwarz_parameters",
    "شبكات_ريلاكساتيون_ريلاكساتيون_سور": "pyamg.relaxation.relaxation.sor",
    "شبكات_ريلاكساتيون_ريلاكساتيون_فك_بلوك_جاكوبي": "pyamg.relaxation.relaxation.fc_block_jacobi",
    "شبكات_ريلاكساتيون_ريلاكساتيون_فك_جاكوبي": "pyamg.relaxation.relaxation.fc_jacobi",
    "شبكات_ريلاكساتيون_ريلاكساتيون_كثير_حدود": "pyamg.relaxation.relaxation.polynomial",
    "شبكات_ريلاكساتيون_ريلاكساتيون_كف_بلوك_جاكوبي": "pyamg.relaxation.relaxation.cf_block_jacobi",
    "شبكات_ريلاكساتيون_ريلاكساتيون_كف_جاكوبي": "pyamg.relaxation.relaxation.cf_jacobi",
    "شبكات_ريلاكساتيون_ريلاكساتيون_ماك_سيستيم": "pyamg.relaxation.relaxation.make_system",
    "شبكات_ريلاكساتيون_سموثينج_تشانج_سموثيرس": "pyamg.relaxation.smoothing.change_smoothers",
    "شبكات_ريلاكساتيون_سموثينج_رهو_D_ينف_A": "pyamg.relaxation.smoothing.rho_D_inv_A",
    "شبكات_ريلاكساتيون_سموثينج_رهو_بلوك_D_ينف_A": "pyamg.relaxation.smoothing.rho_block_D_inv_A",
    "شبكات_ريلاكساتيون_سموثينج_ريبويلد_سموثير": "pyamg.relaxation.smoothing.rebuild_smoother",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_بلوك_جاكوبي": "pyamg.relaxation.smoothing.setup_block_jacobi",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_بلوك_جاوس_سيديل": "pyamg.relaxation.smoothing.setup_block_gauss_seidel",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_تشيبيشيف": "pyamg.relaxation.smoothing.setup_chebyshev",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_جاكوبي": "pyamg.relaxation.smoothing.setup_jacobi",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_جاكوبي_ني": "pyamg.relaxation.smoothing.setup_jacobi_ne",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_جاوس_سيديل": "pyamg.relaxation.smoothing.setup_gauss_seidel",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_جاوس_سيديل_نر": "pyamg.relaxation.smoothing.setup_gauss_seidel_nr",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_جاوس_سيديل_ني": "pyamg.relaxation.smoothing.setup_gauss_seidel_ne",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_جمريس": "pyamg.relaxation.smoothing.setup_gmres",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_ريتشاردسون": "pyamg.relaxation.smoothing.setup_richardson",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_سترينجث_باسيد_ستشوارز": "pyamg.relaxation.smoothing.setup_strength_based_schwarz",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_ستشوارز": "pyamg.relaxation.smoothing.setup_schwarz",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_سور": "pyamg.relaxation.smoothing.setup_sor",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_فك_بلوك_جاكوبي": "pyamg.relaxation.smoothing.setup_fc_block_jacobi",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_فك_جاكوبي": "pyamg.relaxation.smoothing.setup_fc_jacobi",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_كج": "pyamg.relaxation.smoothing.setup_cg",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_كجن": "pyamg.relaxation.smoothing.setup_cgne",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_كجنر": "pyamg.relaxation.smoothing.setup_cgnr",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_كف_بلوك_جاكوبي": "pyamg.relaxation.smoothing.setup_cf_block_jacobi",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_كف_جاكوبي": "pyamg.relaxation.smoothing.setup_cf_jacobi",
    "شبكات_ريلاكساتيون_سموثينج_سيتوب_لاشيء": "pyamg.relaxation.smoothing.setup_none",
    "شبكات_ريلاكساتيون_سموثينج_ماتريكس_اسفورمات": "pyamg.relaxation.smoothing.matrix_asformat",
    "شبكات_ريلاكساتيون_وتيلس_ريلاكساتيون_اس_لينير_وبيراتور": "pyamg.relaxation.utils.relaxation_as_linear_operator",
    "شبكات_سترينجث_افينيتي_ديستانك": "pyamg.strength.affinity_distance",
    "شبكات_سترينجث_الجيبريك_ديستانك": "pyamg.strength.algebraic_distance",
    "شبكات_سترينجث_ديستانك_سترينجث_من_كونيكتيون": "pyamg.strength.distance_strength_of_connection",
    "شبكات_سترينجث_ديستانك_ميسور_كومون": "pyamg.strength.distance_measure_common",
    "شبكات_سترينجث_ريلاكساتيون_فيكتورس": "pyamg.strength.relaxation_vectors",
    "شبكات_سترينجث_كلاسيكال_سترينجث_من_كونيكتيون": "pyamg.strength.classical_strength_of_connection",
    "شبكات_سترينجث_متماثل_سترينجث_من_كونيكتيون": "pyamg.strength.symmetric_strength_of_connection",
    "شبكات_سترينجث_ود_سترينجث_من_كونيكتيون": "pyamg.strength.ode_strength_of_connection",
    "شبكات_سترينجث_يفولوتيون_سترينجث_من_كونيكتيون": "pyamg.strength.evolution_strength_of_connection",
    "شبكات_سترينجث_ينيرجي_باسيد_سترينجث_من_كونيكتيون": "pyamg.strength.energy_based_strength_of_connection",
    "شبكات_فيس_اجفيز_بلوتاجس": "pyamg.vis.aggviz.plotaggs",
    "شبكات_فيس_فتك_وريتير_اكتب_باسيك_ميش": "pyamg.vis.vtk_writer.write_basic_mesh",
    "شبكات_فيس_فتك_وريتير_اكتب_فتو": "pyamg.vis.vtk_writer.write_vtu",
    "شبكات_فيس_فيس_كورس_تشيك_ينبوت": "pyamg.vis.vis_coarse.check_input",
    "شبكات_فيس_فيس_كورس_فيس_اجريجات_جراوبس": "pyamg.vis.vis_coarse.vis_aggregate_groups",
    "شبكات_فيس_فيس_كورس_فيس_سبليتينج": "pyamg.vis.vis_coarse.vis_splitting",
    "شبكات_كلاسيكال_قسّم_CLJP": "pyamg.classical.split.CLJP",
    "شبكات_كلاسيكال_قسّم_CLJ_بك": "pyamg.classical.split.CLJPc",
    "شبكات_كلاسيكال_قسّم_MIS": "pyamg.classical.split.MIS",
    "شبكات_كلاسيكال_قسّم_PMIS": "pyamg.classical.split.PMIS",
    "شبكات_كلاسيكال_قسّم_PMI_سك": "pyamg.classical.split.PMISc",
    "شبكات_كلاسيكال_قسّم_RS": "pyamg.classical.split.RS",
    "شبكات_كلاسيكال_كر_CR": "pyamg.classical.cr.CR",
    "شبكات_كلاسيكال_كر_بينورماليز": "pyamg.classical.cr.binormalize",
    "شبكات_كلاسيكال_كر_روسوم_ستديف": "pyamg.classical.cr.rowsum_stdev",
    "شبكات_كلاسيكال_كلاسيكال_روج_ستوبين_سولفير": "pyamg.classical.classical.ruge_stuben_solver",
    "شبكات_كلاسيكال_ير_مدّد_هيرارتشي": "pyamg.classical.air.extend_hierarchy",
    "شبكات_كلاسيكال_ير_ير_سولفير": "pyamg.classical.air.air_solver",
    "شبكات_كلاسيكال_ينتيربولات_ديريكت_ينتيربولاتيون": "pyamg.classical.interpolate.direct_interpolation",
    "شبكات_كلاسيكال_ينتيربولات_كلاسيكال_ينتيربولاتيون": "pyamg.classical.interpolate.classical_interpolation",
    "شبكات_كلاسيكال_ينتيربولات_لوكال_ير": "pyamg.classical.interpolate.local_air",
    "شبكات_كلاسيكال_ينتيربولات_واحد_بوينت_ينتيربولاتيون": "pyamg.classical.interpolate.one_point_interpolation",
    "شبكات_كلاسيكال_ينتيربولات_ينجيكتيون_ينتيربولاتيون": "pyamg.classical.interpolate.injection_interpolation",
    "شبكات_مولتيليفيل_كورس_جريد_سولفير": "pyamg.multilevel.coarse_grid_solver",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير": "pyamg.multilevel.MultilevelSolver",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير_2": "pyamg.multilevel.multilevel_solver",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير_اسبريكونديتيونير": "pyamg.multilevel.MultilevelSolver.aspreconditioner",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير_بسولف": "pyamg.multilevel.MultilevelSolver.psolve",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير_تشانج_سولف_ماتريكس": "pyamg.multilevel.MultilevelSolver.change_solve_matrix",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير_جريد_كومبليكسيتي": "pyamg.multilevel.MultilevelSolver.grid_complexity",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير_دورة_كومبليكسيتي": "pyamg.multilevel.MultilevelSolver.cycle_complexity",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير_سولف": "pyamg.multilevel.MultilevelSolver.solve",
    "شبكات_مولتيليفيل_مولتيليفيل_سولفير_وبيراتور_كومبليكسيتي": "pyamg.multilevel.MultilevelSolver.operator_complexity",
    "شبكات_وتيل_بارامس_ضبط_تول": "pyamg.util.params.set_tol",
    "شبكات_وتيل_بسر_وتيلس_بسر_جيترو": "pyamg.util.bsr_utils.bsr_getrow",
    "شبكات_وتيل_بسر_وتيلس_بسر_رو_سيتسكالار": "pyamg.util.bsr_utils.bsr_row_setscalar",
    "شبكات_وتيل_بسر_وتيلس_بسر_رو_سيتفيكتور": "pyamg.util.bsr_utils.bsr_row_setvector",
    "شبكات_وتيل_لينالج_ابروكسيمات_سبيكترال_راديوس": "pyamg.util.linalg.approximate_spectral_radius",
    "شبكات_وتيل_لينالج_اكسبي": "pyamg.util.linalg.axpy",
    "شبكات_وتيل_لينالج_بينف_اري": "pyamg.util.linalg.pinv_array",
    "شبكات_وتيل_لينالج_كوند": "pyamg.util.linalg.cond",
    "شبكات_وتيل_لينالج_كونديست": "pyamg.util.linalg.condest",
    "شبكات_وتيل_لينالج_نورم": "pyamg.util.linalg.norm",
    "شبكات_وتيل_لينالج_يشيرميتيان": "pyamg.util.linalg.ishermitian",
    "شبكات_وتيل_لينالج_ينفينيتي_نورم": "pyamg.util.linalg.infinity_norm",
    "شبكات_وتيل_وتيلس_إلى_نوع": "pyamg.util.utils.to_type",
    "شبكات_وتيل_وتيلس_احذف_دياجونال": "pyamg.util.utils.remove_diagonal",
    "شبكات_وتيل_وتيلس_اسفبتيب": "pyamg.util.utils.asfptype",
    "شبكات_وتيل_وتيلس_امالجامات": "pyamg.util.utils.amalgamate",
    "شبكات_وتيل_وتيلس_بروفيل_سولفير": "pyamg.util.utils.profile_solver",
    "شبكات_وتيل_وتيلس_برينت_تابل": "pyamg.util.utils.print_table",
    "شبكات_وتيل_وتيلس_ترونكات_روس": "pyamg.util.utils.truncate_rows",
    "شبكات_وتيل_وتيلس_جلب_بلوك_دياج": "pyamg.util.utils.get_block_diag",
    "شبكات_وتيل_وتيلس_جلب_بلوكسيز": "pyamg.util.utils.get_blocksize",
    "شبكات_وتيل_وتيلس_جلب_دياجونال": "pyamg.util.utils.get_diagonal",
    "شبكات_وتيل_وتيلس_جلب_كبت_بارامس": "pyamg.util.utils.get_Cpt_params",
    "شبكات_وتيل_وتيلس_دياج_سبارس": "pyamg.util.utils.diag_sparse",
    "شبكات_وتيل_وتيلس_سكال_T": "pyamg.util.utils.scale_T",
    "شبكات_وتيل_وتيلس_سكال_بلوك_ينفيرس": "pyamg.util.utils.scale_block_inverse",
    "شبكات_وتيل_وتيلس_سكال_روس": "pyamg.util.utils.scale_rows",
    "شبكات_وتيل_وتيلس_سكال_روس_حسب_لارجيست_ينتري": "pyamg.util.utils.scale_rows_by_largest_entry",
    "شبكات_وتيل_وتيلس_سكال_كولومنس": "pyamg.util.utils.scale_columns",
    "شبكات_وتيل_وتيلس_صفّي_ماتريكس_روس": "pyamg.util.utils.filter_matrix_rows",
    "شبكات_وتيل_وتيلس_صفّي_ماتريكس_كولومنس": "pyamg.util.utils.filter_matrix_columns",
    "شبكات_وتيل_وتيلس_صفّي_وبيراتور": "pyamg.util.utils.filter_operator",
    "شبكات_وتيل_وتيلس_فيكس_ريتورنس": "pyamg.util.utils.fix_returns",
    "شبكات_وتيل_وتيلس_كورد_إلى_ربم": "pyamg.util.utils.coord_to_rbm",
    "شبكات_وتيل_وتيلس_كومبوت_بت_بينف": "pyamg.util.utils.compute_BtBinv",
    "شبكات_وتيل_وتيلس_ليفيليز_سترينجث_ور_اجريجاتيون": "pyamg.util.utils.levelize_strength_or_aggregation",
    "شبكات_وتيل_وتيلس_ليفيليز_سموث_ور_يمبروف_كانديداتيس": "pyamg.util.utils.levelize_smooth_or_improve_candidates",
    "شبكات_وتيل_وتيلس_متماثل_ريسكالينج": "pyamg.util.utils.symmetric_rescaling",
    "شبكات_وتيل_وتيلس_متماثل_ريسكالينج_سا": "pyamg.util.utils.symmetric_rescaling_sa",
    "شبكات_وتيل_وتيلس_نوع_بريب": "pyamg.util.utils.type_prep",
    "شبكات_وتيل_وتيلس_هيرارتشي_سبيكتروم": "pyamg.util.utils.hierarchy_spectrum",
    "شبكات_وتيل_وتيلس_ونامال": "pyamg.util.utils.unamal",
    "شبكات_وتيل_وتيلس_يليمينات_دياج_دوم_نوديس": "pyamg.util.utils.eliminate_diag_dom_nodes",
}

PYAMG_CONSTS = {
    "شبكات_ريلاكساتيون_سموثينج_افتراضي_NITER": "pyamg.relaxation.smoothing.DEFAULT_NITER",
    "شبكات_ريلاكساتيون_سموثينج_افتراضي_SWEEP": "pyamg.relaxation.smoothing.DEFAULT_SWEEP",
}

IMPORT_MODULES = ['pyamg', 'pyamg.aggregation.adaptive', 'pyamg.aggregation.aggregate', 'pyamg.aggregation.aggregation', 'pyamg.aggregation.pairwise', 'pyamg.aggregation.rootnode', 'pyamg.aggregation.smooth', 'pyamg.aggregation.tentative', 'pyamg.blackbox', 'pyamg.classical.air', 'pyamg.classical.classical', 'pyamg.classical.cr', 'pyamg.classical.interpolate', 'pyamg.classical.split', 'pyamg.gallery.advection', 'pyamg.gallery.demo', 'pyamg.gallery.diffusion', 'pyamg.gallery.elasticity', 'pyamg.gallery.example', 'pyamg.gallery.fem', 'pyamg.gallery.laplacian', 'pyamg.gallery.mesh', 'pyamg.gallery.random_sparse', 'pyamg.gallery.stencil', 'pyamg.graph', 'pyamg.graph_ref', 'pyamg.multilevel', 'pyamg.relaxation.chebyshev', 'pyamg.relaxation.relaxation', 'pyamg.relaxation.smoothing', 'pyamg.relaxation.utils', 'pyamg.strength', 'pyamg.util.bsr_utils', 'pyamg.util.linalg', 'pyamg.util.params', 'pyamg.util.utils', 'pyamg.vis.aggviz', 'pyamg.vis.vis_coarse', 'pyamg.vis.vtk_writer']
IMPORT_CHECK = r"(?<![\w.])(?:pyamg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYAMG_HELP = [
    "# pyamg - الحلولات متعددة الشبكات الجبرية",
]

_PYAMG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyamg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYAMG_CONSTS:
        return PYAMG_CONSTS[word]
    if word in PYAMG_FUNCS:
        return PYAMG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYAMG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYAMG_TOKEN.sub(_pyamg_replace, text)
