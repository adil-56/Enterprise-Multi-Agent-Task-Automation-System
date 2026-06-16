from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=15)
pdf.cell(200, 10, txt="Indian AI Startup Ecosystem Report 2024", ln=1, align='C')

pdf.set_font("Arial", size=12)
content = """
Introduction
The Indian Artificial Intelligence startup ecosystem has seen exponential growth over the past few years. With a strong talent pool and increasing venture capital investments, India is emerging as a global hub for AI innovation.

Funding Trends
In 2023, Indian AI startups raised over $1.5 billion in funding across various seed and Series A rounds. The focus has heavily shifted towards Generative AI, healthcare diagnostics, and fintech automation.

Key Players
Several startups have achieved unicorn status, building foundational models for vernacular languages to serve the diverse Indian demographic. E-commerce platforms are increasingly utilizing AI for supply chain optimization and personalized recommendations.

Future Outlook
By 2026, the ecosystem is expected to double in size. Government initiatives such as 'AI for All' are providing necessary infrastructure and policy support to foster responsible AI development.
"""

pdf.multi_cell(0, 10, txt=content)
pdf.output("AI_Startup_Ecosystem.pdf")
print("Generated AI_Startup_Ecosystem.pdf successfully.")
