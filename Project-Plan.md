# Project 3 — Plasma dicing residue and wire-bond reliability

## Objective

This study evaluates which of two silicon plasma-dicing flows most closely reproduces the wire-bond behavior of a qualified blade-saw process across bonding settings and accelerated stress conditions. The engineering decision is whether initial bond strength is a sufficient screen or whether variation in strength and the location of failure change the assessment. All measurements come from an existing packaging experiment.

## Public experimental record

Janet Hopkins and colleagues at SPTS Technologies and STMicroelectronics presented *Analysis and Management of the Effects of Fluorinated Gases during Plasma Dicing* at the 2021 IMAPS Device Packaging Conference. The conference presentation and the extended abstract describe the same experiment. The IMAPS PDF opens directly. Its slide 17 contains numerical tables. The extended abstract is indexed with readable tables, but its publisher redirect could not be independently verified as a working download. A public per-bond instrument export has not been verified.

| Evidence | Location | Planned use |
|---|---|---|
| Aluminum-pad surface chemistry by low-voltage EDX and a subset by XPS | Slides 10–11 and extended abstract Tables II–III | Record elemental atomic percentages and the F/O ratio for each method and process. Keep the initial screening trials distinct from the three flows tested for bonding. |
| Thermosonic bonding of palladium-coated copper wire to aluminum pads | Slide 13 and Table IV | Match the three dicing flows at each of seven bonding settings defined by bonding force and ultrasonic drive. Use the published setting names. |
| Ball shear at initial test and after 217 h at 175 °C | Extended abstract Table V, with charts on slides 14 and 16 | Extract 42 process-by-setting-by-time summaries, each containing a mean and standard deviation. |
| Ball shear after 24 h at 85 °C and 85% relative humidity | Slide 17 and Table VI | Extract 21 group summaries. The slide additionally gives observed minima, maxima, failure-mode percentages, and a 10.3 gf minimum requirement for this test. |
| Pull and shear failure locations after dry heat | Slides 14–16, including the intermediate inspection at 108 h | Distinguish wire-neck breakage, shear within aluminum, and pad peeling. Retain evidence from text, markers and reported counts separately. |

The three reliability flows are blade sawing, plasma dicing with coating 1 and no post-treatment, and plasma dicing with coating 2 and an argon sputter/oxygen flash treatment. The two plasma flows differ in both coating and post-treatment. The chemistry subset has no verified per-bond connection to the mechanical measurements. The process comparison therefore applies to the complete flows.

## Study objectives

1. Quantify the effect of each treatment on measured fluorine and oxygen, and assess agreement between EDX and XPS near the reported F/O criterion.
2. Compare initial mean ball-shear force with the blade reference within each of the seven bonding settings.
3. Determine how strength, dispersion, and the observed failure location change after dry heat and humidity exposure.
4. Identify measurements that could distinguish surface contamination, bonding conditions, and damage within the pad stack.

## Analysis

The primary result will be the difference in mean ball-shear force between each plasma flow and the blade reference at the same setting and stress. Changes from the initial group mean will be computed separately for dry heat and humidity. The 108 h point will be used quantitatively only where values can be recovered with clear axes, legends and acceptable reading precision. The tests are destructive, so changes across time describe groups of bonds.

Strength dispersion will be reported using the published standard deviations. Where a minimum force and the applicable lower limit are both tabulated, the margin will be calculated from the observed minimum. For example, slide 17 reports a nominal-setting minimum of 17.97 gf for coating 2 after humidity exposure. The margin is 17.97 − 10.3 = 7.67 gf. The pass applies to the specimens reported for that cell. It does not estimate a population failure probability.

An observation that six of seven settings showed peeling describes coverage across settings. It cannot be treated as six failures in seven bonds. Published group means will not be expanded into synthetic bond measurements. Inference about lot-to-lot variability or formal process equivalence would require replication details and an engineering equivalence margin. The reported F/O boundary will be labeled product-specific, with rounded values at the boundary flagged.

## Execution plan

| Step | Work | Deliverable |
|---|---|---|
| 1. Verify the source inventory | Identify the publicly retrievable edition, page, table or figure behind each claim. Record the difference between exact values, plot estimates and author observations. Document the available scope if the extended-abstract download remains unavailable. | Source manifest and extraction map |
| 2. Build and audit the dataset | Transcribe process chemistry, strength summaries and failure observations into separate tables. Check every entry a second time against its labeled source. Resolve mixed high/low setting order by name. Log differences in rounding, reported standard deviations, or metadata. | Versioned CSVs, data dictionary and discrepancy log |
| 3. Evaluate surface chemistry | Recalculate F/O where both atomic percentages are given, compare EDX with XPS for matched treatments, and examine F and O separately when the ratio changes. | Surface-chemistry comparison and one annotated figure |
| 4. Evaluate strength across settings | Calculate matched differences from blade sawing, aging changes, standard deviations and applicable minimum-force margins. Keep dry-heat and humidity endpoints separate. | Reproducible notebook, comparison table and plots |
| 5. Interpret failure location | Match reported failure modes to force summaries at the finest supported setting and stress. Identify cases where the average force and peeling suggest different qualification decisions. | Failure-mode matrix and troubleshooting discussion |
| 6. Publish the case study | Rebuild the tables and figures from the verified inputs and check all headline values. Describe the conclusion, confounding and limits of transfer in formal impersonal prose. | GitHub-ready repository, editable Word paper and PDF |

## Sources

- [IMAPS conference presentation — surface measurements on slides 10–11 and reliability data on slides 13–17](https://imapsource.org/api/v1/articles/116397-analysis-and-management-of-the-effects-of-fluorinated-gases-during-plasma-dicing.pdf).
- [SPTS extended abstract — surface chemistry in Tables II–III and strength summaries in Tables V–VI](https://www.spts.com/assets/media/imaps-dpc-2021-extended-abstract-spts-stmicro-17mar-final.pdf).
