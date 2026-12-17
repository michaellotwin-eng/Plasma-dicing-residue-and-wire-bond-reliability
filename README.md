# Plasma dicing residue and wire-bond failure modes

**[Read the full paper (PDF)](paper.pdf)**

## Introduction

Plasma dicing separates chips using reactive gases. Residue on exposed aluminum pads may affect the interface where wire is bonded. A shear test records the force needed to detach the bond, but the same force can correspond to failure in different layers. The analysis examines whether a favorable force comparison also indicates an intact pad.

## Methodology

Hopkins et al. [1, 2] reported one experiment in two formats. The comparison included blade dicing, plasma dicing with coating 1 and no post-treatment, and coating 2 with argon sputtering and an oxygen flash. Seven settings across three processes and three endpoints yielded 63 group summaries. The endpoints were initial testing, 217 hours of dry heat and 24 hours of humidity exposure.

For each setting the blade mean was subtracted from the corresponding plasma mean. Median absolute gaps measure similarity. Subtracting the initial signed gap from the aged signed gap measures relative change. Each setting was omitted in turn to assess sensitivity. Fluorine-to-oxygen atomic ratios from energy-dispersive X-ray spectroscopy (EDX) and X-ray photoelectron spectroscopy (XPS) were evaluated separately.

## Results

Coating 1 stayed closer to the blade control at each endpoint. Omitting one setting at a time gave dry-heat shifts of +0.50 to +1.06 gf for coating 1 and +2.51 to +3.55 gf for coating 2. At the two settings with predominant peeling for coating 2, HH+10% and LH, mean shear exceeded the blade value by 0.68 and 3.02 gf respectively.

*Median absolute shear-force gap from the blade control in gram-force (gf)*

| Process | Initial | Dry heat | Humidity |
|---|---|---|---|
| Coating 1 | 0.17 | 1.00 | 0.29 |
| Coating 2 with flash | 1.05 | 2.00 | 0.62 |

## Discussion

Coating 1 had reported fluorine-to-oxygen ratios of 0.10 by EDX and 0.06 by XPS. Coating 2 with flash gave 0.17 and 0.15. Rounding the underlying XPS percentages allows ratios from 0.14735 to 0.15065, spanning the strict 0.15 criterion. The chemistry lacks per-bond identifiers. Coating and treatment changed together, and independent wafer counts were unavailable. These data cannot identify a chemical cause of peeling.

## Conclusion

Coating 1 most closely tracked the mechanical reference. The coating 2 results show why a force threshold alone can miss damage. Qualification trials should record fracture location alongside force and pair surface measurements with independently processed wafer groups.

## References

1. Hopkins et al. Analysis and Management of the Effects of Fluorinated Gases During Plasma Dicing. IMAPS DPC (2021), presentation, slides 10–17.
2. Hopkins et al. SPTS extended abstract for the same experiment, p. 5, Tables V and VI.

## Supporting analysis

[Companion report (PDF)](Plasma-Dicing-White-Paper.pdf) · [Editable companion report (Word)](Plasma-Dicing-White-Paper.docx) · [Executed analysis notebook](reproduce.ipynb)

<details>
<summary>Detailed measurements, assumptions and source notes</summary>

### Strength and failure analysis

| Median absolute difference from the blade mean across seven settings (gf) | Initial | Dry heat, 217 h | Humidity, 24 h |
|---|---:|---:|---:|
| Coating 1, no post-treatment | 0.17 | 1.00 | 0.29 |
| Coating 2, argon sputter and oxygen flash | 1.05 | 2.00 | 0.62 |

At the two dry-heat settings with predominant shear-test peeling, coating 2 exceeded the matched blade mean by 0.68 gf (HH+10%) and 3.02 gf (LH). After humidity exposure, the smallest observed margin above the 10.3 gf requirement was 5.31 gf. The scope of each failure observation is recorded separately for pull and shear. [Matched differences](results/matched-strength.csv) · [Across-setting summaries](results/setting-summary.csv) · [Force and fracture observations](results/failure-mode-matrix.csv) · [Comparison plot](results/matched-strength.pdf)

### Effect of aging on the shear force difference

Subtracting the initial plasma-minus-blade gap from the aged gap at each setting accounts for differences already present before exposure. After dry heat, the median shift was **+0.61 gf for coating 1 and +3.03 gf for coating 2 with flash**. Omitting each setting in turn gave +0.50 to +1.06 gf and +2.51 to +3.55 gf, respectively. The shift measures relative force changes between destructive-test groups. A positive shift can coexist with pad peeling. [Aging contrasts and omitted-setting ranges](results/aging-contrast.csv)

### Sources and experimental unit

Hopkins and colleagues reported the same experiment in two formats. The directly accessible conference presentation supplies the surface data, humidity results, and failure observations. The indexed extended abstract supplies exact baseline and dry-heat summaries. The publisher redirect prevented direct visual verification of the extended-abstract PDF. Table V values were checked against its indexed numerical text. Every numerical temperature-humidity entry in the working dataset was taken from the presentation. The primary and secondary sources can be inspected independently.

| Source | Extraction |
|---|---|
| [IMAPS presentation, slides 10 and 11](https://imapsource.org/api/v1/articles/116397-analysis-and-management-of-the-effects-of-fluorinated-gases-during-plasma-dicing.pdf#page=10) | Five EDX screening rows and three matched EDX/XPS comparisons on aluminum pads. |
| [IMAPS presentation, slides 13–16](https://imapsource.org/api/v1/articles/116397-analysis-and-management-of-the-effects-of-fluorinated-gases-during-plasma-dicing.pdf#page=13) | Bonding settings, stress conditions, and failure observations at initial test and after 108 and 217 hours of dry heat. |
| [IMAPS presentation, slide 17](https://imapsource.org/api/v1/articles/116397-analysis-and-management-of-the-effects-of-fluorinated-gases-during-plasma-dicing.pdf#page=17) | Mean, SD, minimum, maximum, lower requirement and failure-mode percentages for 21 humidity groups. |
| [SPTS extended abstract, page 5, Tables V and VI](https://www.spts.com/assets/media/imaps-dpc-2021-extended-abstract-spts-stmicro-17mar-final.pdf#page=5) | Forty-two mean/SD pairs at initial test and after 217 hours of dry heat. Table VI cross-checks humidity means and SDs. |

Each strength row represents a process, bonding setting, and stress endpoint. The 63 rows represent 63 group summaries. The number of bonds per group and wafer/lot replication are unverified. Each chemistry row represents one method-specific published composition. Screening and method-comparison tables repeat some source values and do not constitute independent replication.

### Surface chemistry

In the coating 2 screen, untreated pads had 23.39 at.% F and 55.33 at.% O. After five minutes of oxygen treatment, the reported composition was 4.70 at.% F and 69.31 at.% O. The reported F/O ratio fell from 0.42 to 0.07. With argon sputtering and an oxygen flash, the measured values were 6.90 at.% F and 40.00 at.% O, giving a reported ratio of 0.17. Both numerator and denominator changed. These atomic percentages describe composition and provide no absolute areal dose of fluorine. Of these two treated coating 2 variants, only the argon/oxygen-flash flow appears in the wire-bond reliability comparison.

In the matched comparison, coating 1 had reported F/O ratios of 0.10 by EDX and 0.06 by XPS. For coating 2 with the flash treatment, the corresponding ratios were 0.17 and 0.15. The product criterion was strictly below 0.15. The displayed XPS atomic percentages give 5.2/34.9 = 0.1490, but those inputs were themselves rounded. The published precision therefore leaves the XPS classification unresolved. Coating and post-treatment varied together, and the chemistry measurements carry no per-bond identifier.

Allowing half a unit in the last recorded digit of each atomic percentage gives a coating 2 flash XPS ratio range of **0.14735 to 0.15065**. It straddles the strict 0.15 cutoff. EDX remains above the cutoff for that flow, and both methods remain below it for coating 1. The bounds vary numerator and denominator in opposite directions and assume rounding to the precision stored in the CSV. They describe rounding sensitivity only. [Ratio bounds](results/surface-ratios.csv)

### Data dictionary and audit

| File | Row definition and units |
|---|---|
| `data/chemistry.csv` | A row from the screening panel or the matched-method panel. Elemental composition is in atomic percent. F/O is dimensionless. Blank nitrogen values denote an unreported XPS value. The chemistry reference retains the source label without assuming identity with the blade control. |
| `data/settings.csv` | One labeled combination of bond force and ultrasonic drive. Actual numerical process setpoints were not published in slide 13. LH means low force and high drive. HL means high force and low drive. |
| `data/strength.csv` | One destructive ball-shear test group. Force fields are gram-force, temperature is degrees Celsius, humidity is percent RH, and exposure duration is hours. Blank fields denote information unavailable or inapplicable for the endpoint. No dry-heat RH value was assumed. |
| `data/failure_modes.csv` | One author-reported observation, labeled by stress, test and scope. The six affected settings after dry heat are a count of settings with pull-test peeling. Bond-level event counts cannot be recovered from that number. |
| `data/humidity_source_differences.csv` | One discrepant value between slide 17 and Table VI after joining by process and setting name. All 21 means match. Fourteen of 21 SDs differ by 0.01 gf. The original values from both editions are retained in the discrepancy file. |
| `results/surface-ratios.csv` | Published and recalculated F/O for every source row. The categorical comparison refers to the reported ratio and uses the strict 0.15 boundary. |
| `results/surface-chemistry.pdf` | Paired EDX and XPS comparisons with the reported product criterion. |

The original mixed settings appear in the order HL, LH in the abstract and LH, HL in the slides. All strength records were checked by setting name. Slide 10 and slide 11 give slightly different values for coating 1 EDX. Each was retained in its own panel. Slide 13 states a wire diameter of 0.8 mil while the abstract text reports 8 mils. The discrepancy is excluded from any calculation of force per unit area. Force and failure-mode summaries at 108 hours are qualitative in this release.

</details>

## Reproduce

Run the commands below with Python 3.12 from the repository root. The scripts regenerate both plots and four numerical result tables. The fracture observations are a curated interpretation of the source. The notebook executes the same scripts and displays their results.

```shell
python -m pip install -r requirements.txt
python analyze_chemistry.py
python analyze_strength.py
```

## License

The original analysis software and accompanying documentation are available under the [MIT License](LICENSE). The cited experiment, published measurements and third-party materials retain their respective source terms.
