"""Hand corrections applied to the star rows after they are built from the catalogues.

HYG's spectral types for some bright stars are wrong: a composite spectrum gets the
companion's type (Dubhe "F7V", Almach "B8V", Izar "A0"), or a stray value (Capella "M1:").
Stellarium also fills B-V with 0.65 for stars it has no colour for, which made Hadar and
Acrux look like 5,500 degree yellow stars. These tables fix the stars shown on the page.

Values are from the Wikipedia infobox of each star, which cites the paper given in the
comment (SIMBAD refuses automated readers, so it was not queried directly).
Checked November 2026.

Row format (see build_data.py):
  [ra, dec, V, bv, plx, e, src, name, alt, sp, con, hip, flag, fact, (teff)]
The optional 15th field, teff, is a measured surface temperature in kelvin. When present the
page uses it instead of estimating the temperature from B-V.

apply() is idempotent, so it can be run on rows that already carry the corrections.
"""

# hip: (spectral type, B-V or None to keep the catalogue value, teff in K)
STAR_FIX = {
    24608:  ('G8III',    None,  4970),   # Capella Aa. Torres et al. 2015 (Aa G8III, Ab G0III; Teff Aa)
    54061:  ('K0III',    None,  4810),   # Dubhe A. Guenther et al. 2000; Teff Baines et al. 2025
    9640:   ('K2+IIb',   1.37,  4248),   # Almach A. Keenan & McNeil 1989; B-V Bright Star Cat.; Teff Luck 2014
    72105:  ('K0II-III', 0.97,  4755),   # Izar A. Luck & Wepfer 1995; B-V Johnson et al. 1966; Teff Baines et al. 2021
    32246:  ('G8Ib',     1.40,  4591),   # Mebsuta. Nordgren et al. 1999; B-V Johnson et al. 1966; Teff Rosas-Portilla et al. 2022
    100345: ('K0II',     None,  4870),   # Dabih Aa (system K0II+B8V). Tokovinin 2018; Teff Evans & Fekel 1979
    112748: ('G8III',    0.93,  4961),   # Sadalbari. Frasca et al. 2009; B-V Jennens & Helfer 1975; Teff Soubiran et al. 2024
    98505:  ('K1.5V',    None,  4875),   # HD 189733 A. SIMBAD (via Wikipedia); Teff Boyajian et al. 2015
    87937:  ('M4.0V',    1.71,  3195),   # Barnard's Star. Gizis 1997; B-V Koen et al. 2010; Teff Gonzalez Hernandez et al. 2024
    68702:  ('B1III',   -0.23, 25000),   # Hadar Aa. Ausseloos et al. 2006; B-V Bright Star Cat.; Teff Shultz et al. 2019
    60718:  ('B0.5IV',  -0.26, 28950),   # Acrux Aa. Houk 1979; B-V Corben 1966 (AB); Teff Waisberg & Katz 2026 (arXiv:2603.11194)
    42913:  ('A1V',      0.04,  9440),   # Alsephina Aa. Gray et al. 2006; B-V Johnson et al. 1966; Teff Merand et al. 2011
}

# Gaia-only rows that are a second copy of a Hipparcos star already in the list.
# "Gliese 331A" is iota UMa A, which is already there as Talitha (HIP 44127), same position.
DROP_NAMES = {'Gliese 331A'}

# Companions that should share the primary's distance: one system, one arrival date.
# Sirius B had Gaia's 374.48 mas against Sirius A's Hipparcos 379.2 mas.
SHARE_DIST = {'Sirius B': 32349}


def apply(rows, zod):
    """Correct rows in place where possible; return (rows, zod) with dropped rows removed and
    the zodiac stick-figure indices renumbered."""
    best = {}
    for i, r in enumerate(rows):
        if r[11] and (r[11] not in best or r[2] < rows[best[r[11]]][2]):
            best[r[11]] = i
    for hip, (sp, bv, teff) in STAR_FIX.items():
        if hip not in best:
            continue
        r = rows[best[hip]]
        r[9] = sp
        if bv is not None:
            r[3] = bv
        del r[14:]
        r.append(teff)
    for i, r in enumerate(rows):
        hip = SHARE_DIST.get(r[7])
        if hip and r[11] == hip and best.get(hip) != i:
            p = rows[best[hip]]
            r[4], r[5], r[6] = p[4], p[5], p[6]
    keep = [i for i, r in enumerate(rows) if not (r[11] == 0 and r[7] in DROP_NAMES)]
    new_idx = {old: new for new, old in enumerate(keep)}
    rows = [rows[i] for i in keep]
    zod = {ab: [[new_idx[v] for v in pl if v in new_idx] for pl in lines] for ab, lines in zod.items()}
    return rows, zod
