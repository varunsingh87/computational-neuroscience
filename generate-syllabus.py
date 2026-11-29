import reportlab
print(reportlab.__version__)

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

pdf_filename = "Comp_Neuro_ML_Self_Study_Syllabus.pdf"

doc = SimpleDocTemplate(
    pdf_filename,
    pagesize=letter,
    rightMargin=36,
    leftMargin=36,
    topMargin=36,
    bottomMargin=36
)

styles = getSampleStyleSheet()

# Custom Palette
PRIMARY_COLOR = colors.HexColor("#1A365D")   # Deep Navy
SECONDARY_COLOR = colors.HexColor("#2B6CB0") # Slate Blue
ACCENT_COLOR = colors.HexColor("#2C7A7B")    # Teal
TEXT_DARK = colors.HexColor("#2D3748")       # Charcoal
BG_LIGHT = colors.HexColor("#F7FAFC")        # Off-white / light grey
BORDER_COLOR = colors.HexColor("#E2E8F0")

# Styles
title_style = ParagraphStyle(
    'DocTitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=20,
    leading=24,
    textColor=PRIMARY_COLOR,
    spaceAfter=4
)

subtitle_style = ParagraphStyle(
    'DocSubTitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=15,
    textColor=ACCENT_COLOR,
    spaceAfter=12
)

heading1_style = ParagraphStyle(
    'SectionHeading',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=13,
    leading=17,
    textColor=PRIMARY_COLOR,
    spaceBefore=10,
    spaceAfter=6
)

heading2_style = ParagraphStyle(
    'ModuleTitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=15,
    textColor=SECONDARY_COLOR,
    spaceBefore=8,
    spaceAfter=4
)

body_style = ParagraphStyle(
    'BodyTextCustom',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=9,
    leading=12,
    textColor=TEXT_DARK,
    spaceAfter=4
)

bold_body_style = ParagraphStyle(
    'BoldBodyTextCustom',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=9,
    leading=12,
    textColor=TEXT_DARK,
    spaceAfter=4
)

table_header_style = ParagraphStyle(
    'TableHeader',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=9,
    leading=12,
    textColor=colors.white
)

table_cell_style = ParagraphStyle(
    'TableCell',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=8.5,
    leading=11.5,
    textColor=TEXT_DARK
)

story = []

# Title Banner
story.append(Paragraph("Computational Neuroscience & Machine Learning", title_style))
story.append(Paragraph("Ground-Up Self-Study Syllabus & Lab Preparation Roadmap", subtitle_style))
story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_COLOR, spaceAfter=10))

# Objectives Box
obj_html = """<b>PRIMARY OBJECTIVE:</b> Prime yourself for computational neuroscience research (specifically joining a theory/modeling lab) by mastering Machine Learning and Deep Learning from the ground up.<br/>
<b>METHODOLOGY:</b> Bridge dense mathematical theory with hands-on NumPy implementations from scratch before scaling to PyTorch and analyzing neural population representations. Structured specifically to prevent single-session burnout during a heavy academic semester."""

story.append(Paragraph(obj_html, body_style))
story.append(Spacer(1, 8))

# Core Framework & Rules
story.append(Paragraph("Execution Blueprint: The 4-Day Weekly Cadence (45–60 Mins / Day)", heading1_style))

cadence_data = [
    [Paragraph("Day & Focus", table_header_style), Paragraph("Core Action & Requirements", table_header_style)],
    [Paragraph("<b>Day 1: Theory & Derivation</b>", table_cell_style), Paragraph("Read target textbook chapter (ESL / DLB / Papers). Derive target loss function <i>L(&#952;)</i> and parameter gradients <i>&#8711;<sub>&#952;</sub>L</i> on paper.", table_cell_style)],
    [Paragraph("<b>Day 2: NumPy Micro-Build</b>", table_cell_style), Paragraph("Implement Day 1 derivations line-by-line in 15–20 lines of raw NumPy. Test on tiny $2 &#215; 2$ synthetic matrices.", table_cell_style)],
    [Paragraph("<b>Day 3: PyTorch Scaling</b>", table_cell_style), Paragraph("Translate NumPy logic into production PyTorch modules (<code>nn.Module</code>, <code>optim.SGD</code>). Run on standard benchmark datasets.", table_cell_style)],
    [Paragraph("<b>Day 4: Neuro Alignment</b>", table_cell_style), Paragraph("Read target neuro paper figures. Execute neural readout / population analysis (Linear Probes, RSA, GLMs) on extracted representations.", table_cell_style)]
]

cadence_table = Table(cadence_data, colWidths=[1.8*inch, 5.4*inch])
cadence_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), PRIMARY_COLOR),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
]))
story.append(cadence_table)
story.append(Spacer(1, 8))

# Anti-Debugging & Circuit Breakers
story.append(Paragraph("<b>Anti-Burnout Circuit Breakers & Verification Rules:</b>", bold_body_style))
rules_html = """
• <b>15-Minute Circuit Breaker:</b> If NumPy math or gradient updates diverge after 15 minutes, stop. Print <code>torch.autograd.grad</code> outputs on the exact same synthetic input to pinpoint the numerical divergence.<br/>
• <b>Toy-Scale Testing:</b> Never test ground-up math on real datasets. Use $2 &#215; 2$ matrices or small 1D vectors first.<br/>
• <b>Explicit Shape Contracts:</b> Write down all tensor dimensions on paper before coding (e.g., $X &#8801; B &#215; D$, $W &#8801; D &#215; K$).
"""
story.append(Paragraph(rules_html, body_style))
story.append(Spacer(1, 10))

# Modules
story.append(Paragraph("5-Module Core Syllabus", heading1_style))

modules = [
    {
        "title": "Module 1: Empirical Risk Minimization & Linear Readouts",
        "readings": "<b>Textbook Theory:</b> ESL Ch 2 (§2.1–2.4) & Ch 3 (§3.1–3.2) [Supervised setup, expected prediction error, OLS].<br/><b>Neuro Paper:</b> DiCarlo et al. (2012) [Focus on Figs 2 & 3 for linear readout hypotheses].",
        "verification": "ESL §2.3 derives expected squared error minimization E[(Y - f(X))^2]. DiCarlo et al. justifies why linear decoders quantify explicit neural population information.",
        "apis": "<code>torch.nn.Linear</code>, <code>torch.optim.SGD</code>, <code>torch.nn.MSELoss</code>, <code>sklearn.linear_model.Ridge</code>",
        "day1": "Derive Ordinary Least Squares (OLS) solution <i>&#946;&#770; = (X<sup>T</sup>X)<sup>-1</sup>X<sup>T</sup>y</i> and MSE gradient <i>&#8711;<sub>W</sub>L = (1/N)X<sup>T</sup>(XW - Y)</i> on paper.",
        "day2": "Write 15-line gradient descent loop in raw NumPy using a $2 &#215; 2$ synthetic matrix.",
        "day3": "Replace NumPy logic with <code>nn.Linear</code> and <code>optim.SGD</code> in PyTorch on toy data.",
        "day4": "Extract CNN layer activations and fit <code>sklearn.linear_model.Ridge</code> to measure linear decodability."
    },
    {
        "title": "Module 2: Convolutions, Receptive Fields & Regularization",
        "readings": "<b>Textbook Theory:</b> DLB Ch 9 (§9.1–9.3) & DLB Ch 7 (§7.1–7.2, §7.8) [Convolutions, weight decay, Dropout].<br/><b>Neuro Paper:</b> Yamins & DiCarlo (2016) [Goal-driven deep learning models of visual cortex].",
        "verification": "DLB §9.2 derives receptive field math and spatial weight sharing. DLB §7.1 proves weight decay modifies parameter updates via <i>&#8711;&#771; = &#8711; + &#945;&#952;</i>.",
        "apis": "<code>torch.nn.Conv2d</code>, <code>torch.nn.BatchNorm2d</code>, <code>torch.nn.Dropout</code>, <code>torchvision.datasets.CIFAR10</code>",
        "day1": "Derive spatial output size <i>O = (W - K + 2P)/S + 1</i> and layer parameter counts on paper.",
        "day2": "Write a 2D spatial convolution operation over a 2D array using nested loops in NumPy.",
        "day3": "Build a 3-layer CNN on CIFAR-10 in PyTorch; attach BatchNorm and Dropout.",
        "day4": "Plot <code>conv1.weight</code> filters with matplotlib to inspect V1-like Gabor receptive fields."
    },
    {
        "title": "Module 3: Population Geometry & Dimensionality Reduction",
        "readings": "<b>Textbook Theory:</b> ESL Ch 14 (§14.3.1–14.3.5) [PCA and SVD derivations].<br/><b>Neuro Paper:</b> Stringer et al. (2019) [High-dimensional geometry of population responses; Focus on Fig 1].",
        "verification": "ESL §14.3 proves PCA maximizes sample variance via covariance matrix eigenvectors <i>C = (1/N)X<sup>T</sup>X</i>. Stringer et al. uses eigenspectrum power-law decay (<i>a<sup>-&#945;</sup></i>) for neural manifold geometry.",
        "apis": "<code>torch.register_forward_hook</code>, <code>torch.linalg.svd</code>, <code>sklearn.decomposition.PCA</code>",
        "day1": "Derive PCA via covariance matrix eigen-decomposition on paper.",
        "day2": "Implement PCA in NumPy using <code>np.linalg.svd</code>; plot cumulative variance explained.",
        "day3": "Attach a <code>register_forward_hook</code> to extract intermediate CNN activations in PyTorch.",
        "day4": "Run PCA on layer activations; plot eigenspectrum decay to evaluate population manifold dimensionality."
    },
    {
        "title": "Module 4: Neural Encoding Models (LN / GLM)",
        "readings": "<b>Textbook Theory:</b> Sharpee (2013) [Computational neural encoding models review].<br/><b>Neuro Paper:</b> Pillow et al. (2008) [Spatio-temporal GLM neuronal population model].",
        "verification": "Pillow et al. details the LNP/GLM architecture (Stimulus &#8594; Linear Filter &#8594; Exponential Link &#8594; Poisson Spikes).",
        "apis": "<code>statsmodels.api.GLM</code> (with Poisson family), <code>torch.poisson</code>, <code>np.random.poisson</code>",
        "day1": "Derive Poisson log-likelihood <i>log P(k|&#955;) = k log &#955; - &#955; - log(k!)</i> with link <i>&#955; = exp(w<sup>T</sup>x + b)</i>.",
        "day2": "Simulate synthetic Poisson spike trains in NumPy with firing rates <i>&#955;<sub>t</sub></i> and <code>np.random.poisson</code>.",
        "day3": "Fit a Poisson GLM on simulated spike data using <code>statsmodels.api.GLM</code> to recover receptive field weights.",
        "day4": "Compare linear weights recovered via Spike-Triggered Average (STA) versus GLM optimization."
    },
    {
        "title": "Module 5: Representational Similarity Analysis (RSA)",
        "readings": "<b>Textbook Theory:</b> Kriegeskorte et al. (2008) [RSA framework and dissimilarity metrics].<br/><b>Neuro Paper:</b> Yamins & DiCarlo (2016) [Core brain alignment metrics section].",
        "verification": "Kriegeskorte et al. defines Representational Dissimilarity Matrices (RDMs) using 1 - Pearson r and Spearman rank correlation for RDM comparison.",
        "apis": "<code>scipy.spatial.distance.pdist</code>, <code>scipy.spatial.distance.squareform</code>, <code>scipy.stats.spearmanr</code>",
        "day1": "Formalize pairwise distance math <i>d<sub>ij</sub> = 1 - Pearson_r(x<sub>i</sub>, x<sub>j</sub>)</i> on paper.",
        "day2": "Write RDM generation function using <code>scipy.spatial.distance.pdist(activations, metric='correlation')</code>.",
        "day3": "Pass test images through supervised vs. random CNNs; extract layer activations.",
        "day4": "Compute Spearman rank correlation between RDMs to measure brain-model alignment."
    }
]

for m in modules:
    mod_story = []
    mod_story.append(Paragraph(m["title"], heading2_style))
    
    table_data = [
        [Paragraph("Target Readings", table_header_style), Paragraph(m["readings"], table_cell_style)],
        [Paragraph("Reading Verification", table_header_style), Paragraph(m["verification"], table_cell_style)],
        [Paragraph("API / Code Anchors", table_header_style), Paragraph(m["apis"], table_cell_style)],
        [Paragraph("Day 1: Math & Paper", table_header_style), Paragraph(m["day1"], table_cell_style)],
        [Paragraph("Day 2: NumPy Build", table_header_style), Paragraph(m["day2"], table_cell_style)],
        [Paragraph("Day 3: PyTorch Scaling", table_header_style), Paragraph(m["day3"], table_cell_style)],
        [Paragraph("Day 4: Neuro Alignment", table_header_style), Paragraph(m["day4"], table_cell_style)]
    ]
    
    t = Table(table_data, colWidths=[1.6*inch, 5.6*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), SECONDARY_COLOR),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (1,0), (1,-1), [colors.white, BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    
    mod_story.append(t)
    mod_story.append(Spacer(1, 6))
    story.append(KeepTogether(mod_story))

doc.build(story)
print("PDF generated successfully:", os.path.getsize(pdf_filename), "bytes")