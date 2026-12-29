Last updated: 2026-12-02

# مكتبة pyamg للغة APL

الحلولات متعددة الشبكات الجبرية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyamg`.

## التثبيت

```
عمار مكتبة تحميل pyamg
```

أو من داخل مشروعك:

```apl
استورد pyamg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyamg`، فلازم تكون متسطبة:

```
pip install pyamg
```

## الكلمات اللي بتضيفها

**205 عنصراً عربياً** (الدوال: 203، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `شبكات_اجريجاتيون_اجريجات_بالانسيد_لويد_اجريجاتيون` | `pyamg.aggregation.aggregate.balanced_lloyd_aggregation` | دالة |
| `شبكات_اجريجاتيون_اجريجات_بيرويس_اجريجاتيون` | `pyamg.aggregation.aggregate.pairwise_aggregation` | دالة |
| `شبكات_اجريجاتيون_اجريجات_ستاندارد_اجريجاتيون` | `pyamg.aggregation.aggregate.standard_aggregation` | دالة |
| `شبكات_اجريجاتيون_اجريجات_لويد_اجريجاتيون` | `pyamg.aggregation.aggregate.lloyd_aggregation` | دالة |
| `شبكات_اجريجاتيون_اجريجات_ميتيس_اجريجاتيون` | `pyamg.aggregation.aggregate.metis_aggregation` | دالة |
| `شبكات_اجريجاتيون_اجريجات_نيف_اجريجاتيون` | `pyamg.aggregation.aggregate.naive_aggregation` | دالة |
| `شبكات_اجريجاتيون_اجريجاتيون_سموثيد_اجريجاتيون_سولفير` | `pyamg.aggregation.aggregation.smoothed_aggregation_solver` | دالة |
| `شبكات_اجريجاتيون_ادابتيف_ادابتيف_سا_سولفير` | `pyamg.aggregation.adaptive.adaptive_sa_solver` | دالة |
| `شبكات_اجريجاتيون_ادابتيف_جينيرال_سيتوب_ستاج` | `pyamg.aggregation.adaptive.general_setup_stage` | دالة |
| `شبكات_اجريجاتيون_ادابتيف_ونباك_ارج` | `pyamg.aggregation.adaptive.unpack_arg` | دالة |
| `شبكات_اجريجاتيون_ادابتيف_يليمينات_لوكال_كانديداتيس` | `pyamg.aggregation.adaptive.eliminate_local_candidates` | دالة |
| `شبكات_اجريجاتيون_ادابتيف_ينيتيال_سيتوب_ستاج` | `pyamg.aggregation.adaptive.initial_setup_stage` | دالة |
| `شبكات_اجريجاتيون_بيرويس_بيرويس_سولفير` | `pyamg.aggregation.pairwise.pairwise_solver` | دالة |
| `شبكات_اجريجاتيون_تينتاتيف_فيت_كانديداتيس` | `pyamg.aggregation.tentative.fit_candidates` | دالة |
| `شبكات_اجريجاتيون_روتنود_روتنود_سولفير` | `pyamg.aggregation.rootnode.rootnode_solver` | دالة |
| `شبكات_اجريجاتيون_سموث_ابلي_جيفينس` | `pyamg.aggregation.smooth.apply_givens` | دالة |
| `شبكات_اجريجاتيون_سموث_جاكوبي_برولونجاتيون_سموثير` | `pyamg.aggregation.smooth.jacobi_prolongation_smoother` | دالة |
| `شبكات_اجريجاتيون_سموث_جمريس_برولونجاتيون_سموثينج` | `pyamg.aggregation.smooth.gmres_prolongation_smoothing` | دالة |
| `شبكات_اجريجاتيون_سموث_ريتشاردسون_برولونجاتيون_سموثير` | `pyamg.aggregation.smooth.richardson_prolongation_smoother` | دالة |
| `شبكات_اجريجاتيون_سموث_ساتيسفي_كونسترينتس` | `pyamg.aggregation.smooth.satisfy_constraints` | دالة |
| `شبكات_اجريجاتيون_سموث_كج_برولونجاتيون_سموثينج` | `pyamg.aggregation.smooth.cg_prolongation_smoothing` | دالة |
| `شبكات_اجريجاتيون_سموث_كجنر_برولونجاتيون_سموثينج` | `pyamg.aggregation.smooth.cgnr_prolongation_smoothing` | دالة |
| `شبكات_اجريجاتيون_سموث_ينيرجي_برولونجاتيون_سموثير` | `pyamg.aggregation.smooth.energy_prolongation_smoother` | دالة |
| `شبكات_بلاكبوكس_سولف` | `pyamg.blackbox.solve` | دالة |
| `شبكات_بلاكبوكس_سولفير` | `pyamg.blackbox.solver` | دالة |
| `شبكات_بلاكبوكس_سولفير_كونفيجوراتيون` | `pyamg.blackbox.solver_configuration` | دالة |
| `شبكات_بلاكبوكس_ماك_كسر` | `pyamg.blackbox.make_csr` | دالة |
| `شبكات_جاليري_ادفيكتيون_ادفيكتيون_2_د` | `pyamg.gallery.advection.advection_2d` | دالة |
| `شبكات_جاليري_ديفوسيون_ديفوسيون_ستينسيل_2_د` | `pyamg.gallery.diffusion.diffusion_stencil_2d` | دالة |
| `شبكات_جاليري_ديفوسيون_ديفوسيون_ستينسيل_3_د` | `pyamg.gallery.diffusion.diffusion_stencil_3d` | دالة |
| `شبكات_جاليري_ستينسيل_ستينسيل_جريد` | `pyamg.gallery.stencil.stencil_grid` | دالة |
| `شبكات_جاليري_عشوائي_سبارس_سبراند` | `pyamg.gallery.random_sparse.sprand` | دالة |
| `شبكات_جاليري_فيم_ابليبك` | `pyamg.gallery.fem.applybc` | دالة |
| `شبكات_جاليري_فيم_تشيك_ميش` | `pyamg.gallery.fem.check_mesh` | دالة |
| `شبكات_جاليري_فيم_جرادجرادفورم` | `pyamg.gallery.fem.gradgradform` | دالة |
| `شبكات_جاليري_فيم_جينيرات_كوادراتيك` | `pyamg.gallery.fem.generate_quadratic` | دالة |
| `شبكات_جاليري_فيم_دياميتير` | `pyamg.gallery.fem.diameter` | دالة |
| `شبكات_جاليري_فيم_ديفورم` | `pyamg.gallery.fem.divform` | دالة |
| `شبكات_جاليري_فيم_ريفين_2_دتري` | `pyamg.gallery.fem.refine2dtri` | دالة |
| `شبكات_جاليري_فيم_ستوكيس` | `pyamg.gallery.fem.stokes` | دالة |
| `شبكات_جاليري_فيم_ل_2_نورم` | `pyamg.gallery.fem.l2norm` | دالة |
| `شبكات_جاليري_فيم_موديل` | `pyamg.gallery.fem.model` | دالة |
| `شبكات_جاليري_فيم_ميش` | `pyamg.gallery.fem.Mesh` | دالة |
| `شبكات_جاليري_فيم_ميش_جينيرات_كوادراتيك` | `pyamg.gallery.fem.Mesh.generate_quadratic` | دالة |
| `شبكات_جاليري_فيم_ميش_ريفين` | `pyamg.gallery.fem.Mesh.refine` | دالة |
| `شبكات_جاليري_فيم_ميش_سموث` | `pyamg.gallery.fem.Mesh.smooth` | دالة |
| `شبكات_جاليري_لابلاسيان_بويسون` | `pyamg.gallery.laplacian.poisson` | دالة |
| `شبكات_جاليري_لابلاسيان_جاوج_لابلاسيان` | `pyamg.gallery.laplacian.gauge_laplacian` | دالة |
| `شبكات_جاليري_ميش_ريجولار_تريانجل_ميش` | `pyamg.gallery.mesh.regular_triangle_mesh` | دالة |
| `شبكات_جاليري_يكسامبل_حمّل_يكسامبل` | `pyamg.gallery.example.load_example` | دالة |
| `شبكات_جاليري_يلاستيسيتي_ب_12_د_لوكال` | `pyamg.gallery.elasticity.p12d_local` | دالة |
| `شبكات_جاليري_يلاستيسيتي_ب_13_د_لوكال` | `pyamg.gallery.elasticity.p13d_local` | دالة |
| `شبكات_جاليري_يلاستيسيتي_ق_12_د` | `pyamg.gallery.elasticity.q12d` | دالة |
| `شبكات_جاليري_يلاستيسيتي_ق_12_د_لوكال` | `pyamg.gallery.elasticity.q12d_local` | دالة |
| `شبكات_جاليري_يلاستيسيتي_لينير_يلاستيسيتي` | `pyamg.gallery.elasticity.linear_elasticity` | دالة |
| `شبكات_جاليري_يلاستيسيتي_لينير_يلاستيسيتي_ب_1` | `pyamg.gallery.elasticity.linear_elasticity_p1` | دالة |
| `شبكات_جراف_اسجراف` | `pyamg.graph.asgraph` | دالة |
| `شبكات_جراف_بالانسيد_لويد_كلوستير` | `pyamg.graph.balanced_lloyd_cluster` | دالة |
| `شبكات_جراف_بريدث_أول_سيرتش` | `pyamg.graph.breadth_first_search` | دالة |
| `شبكات_جراف_بسيودو_بيريفيرال_نود` | `pyamg.graph.pseudo_peripheral_node` | دالة |
| `شبكات_جراف_بيلمان_فورد` | `pyamg.graph.bellman_ford` | دالة |
| `شبكات_جراف_ريف_بيلمان_فورد_بالانسيد_ريفيرينك` | `pyamg.graph_ref.bellman_ford_balanced_reference` | دالة |
| `شبكات_جراف_ريف_بيلمان_فورد_ريفيرينك` | `pyamg.graph_ref.bellman_ford_reference` | دالة |
| `شبكات_جراف_فيرتيكس_كولورينج` | `pyamg.graph.vertex_coloring` | دالة |
| `شبكات_جراف_كمينسب_سيد` | `pyamg.graph.kmeanspp_seed` | دالة |
| `شبكات_جراف_كونيكتيد_كومبونينتس` | `pyamg.graph.connected_components` | دالة |
| `شبكات_جراف_لويد_كلوستير` | `pyamg.graph.lloyd_cluster` | دالة |
| `شبكات_جراف_ماكسيمال_ينديبيندينت_ضبط` | `pyamg.graph.maximal_independent_set` | دالة |
| `شبكات_جراف_متماثل_ركم` | `pyamg.graph.symmetric_rcm` | دالة |
| `شبكات_جراف_ميتيس_قسّم` | `pyamg.graph.metis_partition` | دالة |
| `شبكات_ريلاكساتيون_تشيبيشيف_تشيبيشيف_كثير_حدود_كويفيسينتس` | `pyamg.relaxation.chebyshev.chebyshev_polynomial_coefficients` | دالة |
| `شبكات_ريلاكساتيون_تشيبيشيف_ملس_كثير_حدود_كويفيسينتس` | `pyamg.relaxation.chebyshev.mls_polynomial_coefficients` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_بلوك_جاكوبي` | `pyamg.relaxation.relaxation.block_jacobi` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_بلوك_جاوس_سيديل` | `pyamg.relaxation.relaxation.block_gauss_seidel` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_جاكوبي` | `pyamg.relaxation.relaxation.jacobi` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_جاكوبي_ني` | `pyamg.relaxation.relaxation.jacobi_ne` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_جاكوبي_ينديكسيد` | `pyamg.relaxation.relaxation.jacobi_indexed` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_جاوس_سيديل` | `pyamg.relaxation.relaxation.gauss_seidel` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_جاوس_سيديل_نر` | `pyamg.relaxation.relaxation.gauss_seidel_nr` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_جاوس_سيديل_ني` | `pyamg.relaxation.relaxation.gauss_seidel_ne` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_جاوس_سيديل_ينديكسيد` | `pyamg.relaxation.relaxation.gauss_seidel_indexed` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_ستشوارز` | `pyamg.relaxation.relaxation.schwarz` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_ستشوارز_باراميتيرس` | `pyamg.relaxation.relaxation.schwarz_parameters` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_سور` | `pyamg.relaxation.relaxation.sor` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_فك_بلوك_جاكوبي` | `pyamg.relaxation.relaxation.fc_block_jacobi` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_فك_جاكوبي` | `pyamg.relaxation.relaxation.fc_jacobi` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_كثير_حدود` | `pyamg.relaxation.relaxation.polynomial` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_كف_بلوك_جاكوبي` | `pyamg.relaxation.relaxation.cf_block_jacobi` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_كف_جاكوبي` | `pyamg.relaxation.relaxation.cf_jacobi` | دالة |
| `شبكات_ريلاكساتيون_ريلاكساتيون_ماك_سيستيم` | `pyamg.relaxation.relaxation.make_system` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_تشانج_سموثيرس` | `pyamg.relaxation.smoothing.change_smoothers` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_رهو_D_ينف_A` | `pyamg.relaxation.smoothing.rho_D_inv_A` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_رهو_بلوك_D_ينف_A` | `pyamg.relaxation.smoothing.rho_block_D_inv_A` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_ريبويلد_سموثير` | `pyamg.relaxation.smoothing.rebuild_smoother` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_بلوك_جاكوبي` | `pyamg.relaxation.smoothing.setup_block_jacobi` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_بلوك_جاوس_سيديل` | `pyamg.relaxation.smoothing.setup_block_gauss_seidel` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_تشيبيشيف` | `pyamg.relaxation.smoothing.setup_chebyshev` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_جاكوبي` | `pyamg.relaxation.smoothing.setup_jacobi` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_جاكوبي_ني` | `pyamg.relaxation.smoothing.setup_jacobi_ne` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_جاوس_سيديل` | `pyamg.relaxation.smoothing.setup_gauss_seidel` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_جاوس_سيديل_نر` | `pyamg.relaxation.smoothing.setup_gauss_seidel_nr` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_جاوس_سيديل_ني` | `pyamg.relaxation.smoothing.setup_gauss_seidel_ne` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_جمريس` | `pyamg.relaxation.smoothing.setup_gmres` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_ريتشاردسون` | `pyamg.relaxation.smoothing.setup_richardson` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_سترينجث_باسيد_ستشوارز` | `pyamg.relaxation.smoothing.setup_strength_based_schwarz` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_ستشوارز` | `pyamg.relaxation.smoothing.setup_schwarz` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_سور` | `pyamg.relaxation.smoothing.setup_sor` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_فك_بلوك_جاكوبي` | `pyamg.relaxation.smoothing.setup_fc_block_jacobi` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_فك_جاكوبي` | `pyamg.relaxation.smoothing.setup_fc_jacobi` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_كج` | `pyamg.relaxation.smoothing.setup_cg` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_كجن` | `pyamg.relaxation.smoothing.setup_cgne` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_كجنر` | `pyamg.relaxation.smoothing.setup_cgnr` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_كف_بلوك_جاكوبي` | `pyamg.relaxation.smoothing.setup_cf_block_jacobi` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_كف_جاكوبي` | `pyamg.relaxation.smoothing.setup_cf_jacobi` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_سيتوب_لاشيء` | `pyamg.relaxation.smoothing.setup_none` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_ماتريكس_اسفورمات` | `pyamg.relaxation.smoothing.matrix_asformat` | دالة |
| `شبكات_ريلاكساتيون_وتيلس_ريلاكساتيون_اس_لينير_وبيراتور` | `pyamg.relaxation.utils.relaxation_as_linear_operator` | دالة |
| `شبكات_سترينجث_افينيتي_ديستانك` | `pyamg.strength.affinity_distance` | دالة |
| `شبكات_سترينجث_الجيبريك_ديستانك` | `pyamg.strength.algebraic_distance` | دالة |
| `شبكات_سترينجث_ديستانك_سترينجث_من_كونيكتيون` | `pyamg.strength.distance_strength_of_connection` | دالة |
| `شبكات_سترينجث_ديستانك_ميسور_كومون` | `pyamg.strength.distance_measure_common` | دالة |
| `شبكات_سترينجث_ريلاكساتيون_فيكتورس` | `pyamg.strength.relaxation_vectors` | دالة |
| `شبكات_سترينجث_كلاسيكال_سترينجث_من_كونيكتيون` | `pyamg.strength.classical_strength_of_connection` | دالة |
| `شبكات_سترينجث_متماثل_سترينجث_من_كونيكتيون` | `pyamg.strength.symmetric_strength_of_connection` | دالة |
| `شبكات_سترينجث_ود_سترينجث_من_كونيكتيون` | `pyamg.strength.ode_strength_of_connection` | دالة |
| `شبكات_سترينجث_يفولوتيون_سترينجث_من_كونيكتيون` | `pyamg.strength.evolution_strength_of_connection` | دالة |
| `شبكات_سترينجث_ينيرجي_باسيد_سترينجث_من_كونيكتيون` | `pyamg.strength.energy_based_strength_of_connection` | دالة |
| `شبكات_فيس_اجفيز_بلوتاجس` | `pyamg.vis.aggviz.plotaggs` | دالة |
| `شبكات_فيس_فتك_وريتير_اكتب_باسيك_ميش` | `pyamg.vis.vtk_writer.write_basic_mesh` | دالة |
| `شبكات_فيس_فتك_وريتير_اكتب_فتو` | `pyamg.vis.vtk_writer.write_vtu` | دالة |
| `شبكات_فيس_فيس_كورس_تشيك_ينبوت` | `pyamg.vis.vis_coarse.check_input` | دالة |
| `شبكات_فيس_فيس_كورس_فيس_اجريجات_جراوبس` | `pyamg.vis.vis_coarse.vis_aggregate_groups` | دالة |
| `شبكات_فيس_فيس_كورس_فيس_سبليتينج` | `pyamg.vis.vis_coarse.vis_splitting` | دالة |
| `شبكات_كلاسيكال_قسّم_CLJP` | `pyamg.classical.split.CLJP` | دالة |
| `شبكات_كلاسيكال_قسّم_CLJ_بك` | `pyamg.classical.split.CLJPc` | دالة |
| `شبكات_كلاسيكال_قسّم_MIS` | `pyamg.classical.split.MIS` | دالة |
| `شبكات_كلاسيكال_قسّم_PMIS` | `pyamg.classical.split.PMIS` | دالة |
| `شبكات_كلاسيكال_قسّم_PMI_سك` | `pyamg.classical.split.PMISc` | دالة |
| `شبكات_كلاسيكال_قسّم_RS` | `pyamg.classical.split.RS` | دالة |
| `شبكات_كلاسيكال_كر_CR` | `pyamg.classical.cr.CR` | دالة |
| `شبكات_كلاسيكال_كر_بينورماليز` | `pyamg.classical.cr.binormalize` | دالة |
| `شبكات_كلاسيكال_كر_روسوم_ستديف` | `pyamg.classical.cr.rowsum_stdev` | دالة |
| `شبكات_كلاسيكال_كلاسيكال_روج_ستوبين_سولفير` | `pyamg.classical.classical.ruge_stuben_solver` | دالة |
| `شبكات_كلاسيكال_ير_مدّد_هيرارتشي` | `pyamg.classical.air.extend_hierarchy` | دالة |
| `شبكات_كلاسيكال_ير_ير_سولفير` | `pyamg.classical.air.air_solver` | دالة |
| `شبكات_كلاسيكال_ينتيربولات_ديريكت_ينتيربولاتيون` | `pyamg.classical.interpolate.direct_interpolation` | دالة |
| `شبكات_كلاسيكال_ينتيربولات_كلاسيكال_ينتيربولاتيون` | `pyamg.classical.interpolate.classical_interpolation` | دالة |
| `شبكات_كلاسيكال_ينتيربولات_لوكال_ير` | `pyamg.classical.interpolate.local_air` | دالة |
| `شبكات_كلاسيكال_ينتيربولات_واحد_بوينت_ينتيربولاتيون` | `pyamg.classical.interpolate.one_point_interpolation` | دالة |
| `شبكات_كلاسيكال_ينتيربولات_ينجيكتيون_ينتيربولاتيون` | `pyamg.classical.interpolate.injection_interpolation` | دالة |
| `شبكات_مولتيليفيل_كورس_جريد_سولفير` | `pyamg.multilevel.coarse_grid_solver` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير` | `pyamg.multilevel.MultilevelSolver` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير_2` | `pyamg.multilevel.multilevel_solver` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير_اسبريكونديتيونير` | `pyamg.multilevel.MultilevelSolver.aspreconditioner` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير_بسولف` | `pyamg.multilevel.MultilevelSolver.psolve` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير_تشانج_سولف_ماتريكس` | `pyamg.multilevel.MultilevelSolver.change_solve_matrix` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير_جريد_كومبليكسيتي` | `pyamg.multilevel.MultilevelSolver.grid_complexity` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير_دورة_كومبليكسيتي` | `pyamg.multilevel.MultilevelSolver.cycle_complexity` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير_سولف` | `pyamg.multilevel.MultilevelSolver.solve` | دالة |
| `شبكات_مولتيليفيل_مولتيليفيل_سولفير_وبيراتور_كومبليكسيتي` | `pyamg.multilevel.MultilevelSolver.operator_complexity` | دالة |
| `شبكات_وتيل_بارامس_ضبط_تول` | `pyamg.util.params.set_tol` | دالة |
| `شبكات_وتيل_بسر_وتيلس_بسر_جيترو` | `pyamg.util.bsr_utils.bsr_getrow` | دالة |
| `شبكات_وتيل_بسر_وتيلس_بسر_رو_سيتسكالار` | `pyamg.util.bsr_utils.bsr_row_setscalar` | دالة |
| `شبكات_وتيل_بسر_وتيلس_بسر_رو_سيتفيكتور` | `pyamg.util.bsr_utils.bsr_row_setvector` | دالة |
| `شبكات_وتيل_لينالج_ابروكسيمات_سبيكترال_راديوس` | `pyamg.util.linalg.approximate_spectral_radius` | دالة |
| `شبكات_وتيل_لينالج_اكسبي` | `pyamg.util.linalg.axpy` | دالة |
| `شبكات_وتيل_لينالج_بينف_اري` | `pyamg.util.linalg.pinv_array` | دالة |
| `شبكات_وتيل_لينالج_كوند` | `pyamg.util.linalg.cond` | دالة |
| `شبكات_وتيل_لينالج_كونديست` | `pyamg.util.linalg.condest` | دالة |
| `شبكات_وتيل_لينالج_نورم` | `pyamg.util.linalg.norm` | دالة |
| `شبكات_وتيل_لينالج_يشيرميتيان` | `pyamg.util.linalg.ishermitian` | دالة |
| `شبكات_وتيل_لينالج_ينفينيتي_نورم` | `pyamg.util.linalg.infinity_norm` | دالة |
| `شبكات_وتيل_وتيلس_إلى_نوع` | `pyamg.util.utils.to_type` | دالة |
| `شبكات_وتيل_وتيلس_احذف_دياجونال` | `pyamg.util.utils.remove_diagonal` | دالة |
| `شبكات_وتيل_وتيلس_اسفبتيب` | `pyamg.util.utils.asfptype` | دالة |
| `شبكات_وتيل_وتيلس_امالجامات` | `pyamg.util.utils.amalgamate` | دالة |
| `شبكات_وتيل_وتيلس_بروفيل_سولفير` | `pyamg.util.utils.profile_solver` | دالة |
| `شبكات_وتيل_وتيلس_برينت_تابل` | `pyamg.util.utils.print_table` | دالة |
| `شبكات_وتيل_وتيلس_ترونكات_روس` | `pyamg.util.utils.truncate_rows` | دالة |
| `شبكات_وتيل_وتيلس_جلب_بلوك_دياج` | `pyamg.util.utils.get_block_diag` | دالة |
| `شبكات_وتيل_وتيلس_جلب_بلوكسيز` | `pyamg.util.utils.get_blocksize` | دالة |
| `شبكات_وتيل_وتيلس_جلب_دياجونال` | `pyamg.util.utils.get_diagonal` | دالة |
| `شبكات_وتيل_وتيلس_جلب_كبت_بارامس` | `pyamg.util.utils.get_Cpt_params` | دالة |
| `شبكات_وتيل_وتيلس_دياج_سبارس` | `pyamg.util.utils.diag_sparse` | دالة |
| `شبكات_وتيل_وتيلس_سكال_T` | `pyamg.util.utils.scale_T` | دالة |
| `شبكات_وتيل_وتيلس_سكال_بلوك_ينفيرس` | `pyamg.util.utils.scale_block_inverse` | دالة |
| `شبكات_وتيل_وتيلس_سكال_روس` | `pyamg.util.utils.scale_rows` | دالة |
| `شبكات_وتيل_وتيلس_سكال_روس_حسب_لارجيست_ينتري` | `pyamg.util.utils.scale_rows_by_largest_entry` | دالة |
| `شبكات_وتيل_وتيلس_سكال_كولومنس` | `pyamg.util.utils.scale_columns` | دالة |
| `شبكات_وتيل_وتيلس_صفّي_ماتريكس_روس` | `pyamg.util.utils.filter_matrix_rows` | دالة |
| `شبكات_وتيل_وتيلس_صفّي_ماتريكس_كولومنس` | `pyamg.util.utils.filter_matrix_columns` | دالة |
| `شبكات_وتيل_وتيلس_صفّي_وبيراتور` | `pyamg.util.utils.filter_operator` | دالة |
| `شبكات_وتيل_وتيلس_فيكس_ريتورنس` | `pyamg.util.utils.fix_returns` | دالة |
| `شبكات_وتيل_وتيلس_كورد_إلى_ربم` | `pyamg.util.utils.coord_to_rbm` | دالة |
| `شبكات_وتيل_وتيلس_كومبوت_بت_بينف` | `pyamg.util.utils.compute_BtBinv` | دالة |
| `شبكات_وتيل_وتيلس_ليفيليز_سترينجث_ور_اجريجاتيون` | `pyamg.util.utils.levelize_strength_or_aggregation` | دالة |
| `شبكات_وتيل_وتيلس_ليفيليز_سموث_ور_يمبروف_كانديداتيس` | `pyamg.util.utils.levelize_smooth_or_improve_candidates` | دالة |
| `شبكات_وتيل_وتيلس_متماثل_ريسكالينج` | `pyamg.util.utils.symmetric_rescaling` | دالة |
| `شبكات_وتيل_وتيلس_متماثل_ريسكالينج_سا` | `pyamg.util.utils.symmetric_rescaling_sa` | دالة |
| `شبكات_وتيل_وتيلس_نوع_بريب` | `pyamg.util.utils.type_prep` | دالة |
| `شبكات_وتيل_وتيلس_هيرارتشي_سبيكتروم` | `pyamg.util.utils.hierarchy_spectrum` | دالة |
| `شبكات_وتيل_وتيلس_ونامال` | `pyamg.util.utils.unamal` | دالة |
| `شبكات_وتيل_وتيلس_يليمينات_دياج_دوم_نوديس` | `pyamg.util.utils.eliminate_diag_dom_nodes` | دالة |
| `شبكات_ريلاكساتيون_سموثينج_افتراضي_NITER` | `pyamg.relaxation.smoothing.DEFAULT_NITER` | ثابت |
| `شبكات_ريلاكساتيون_سموثينج_افتراضي_SWEEP` | `pyamg.relaxation.smoothing.DEFAULT_SWEEP` | ثابت |
