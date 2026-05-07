from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, mm
from reportlab.pdfgen import canvas
from datetime import datetime
import pandas as pd
import os

def export_projects_to_pdf(projects_df, filename="laporan_projek.pdf"):
    """Export projects data to PDF"""
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    styles = getSampleStyleSheet()
    title_style = styles['Title']
    heading_style = styles['Heading2']
    normal_style = styles['Normal']
    
    story = []
    
    # Title
    story.append(Paragraph("Laporan Pemantauan Projek Terengganu", title_style))
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(f"SPIKE-T - Sistem Pemantauan Projek Bersepadu", heading_style))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph(f"Dijana pada: {datetime.now().strftime('%d/%m/%Y %H:%M')}", normal_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Summary statistics
    story.append(Paragraph("Ringkasan Statistik", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    total_allocation = projects_df['allocation'].sum()
    total_expenditure = projects_df['expenditure'].sum()
    avg_progress = projects_df['progress'].mean()
    
    stats_data = [
        ["Jumlah Projek", str(len(projects_df))],
        ["Jumlah Peruntukan", f"RM{total_allocation:.2f} Juta"],
        ["Jumlah Perbelanjaan", f"RM{total_expenditure:.2f} Juta"],
        ["Kadar Penyerapan", f"{(total_expenditure/total_allocation*100):.1f}%"],
        ["Purata Progress", f"{avg_progress:.1f}%"]
    ]
    
    stats_table = Table(stats_data, colWidths=[3*inch, 2*inch])
    stats_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.grey),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('BACKGROUND', (1, 0), (1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(stats_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Projects table
    story.append(Paragraph("Senarai Projek", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Prepare table data
    table_data = [["ID", "Nama Projek", "Lokasi", "Status", "Peruntukan", "Progress"]]
    for _, row in projects_df.iterrows():
        table_data.append([
            row['project_id'],
            row['name'][:30],
            row['location'],
            row['status'],
            f"RM{row['allocation']:.1f}J",
            f"{row['progress']}%"
        ])
    
    proj_table = Table(table_data, colWidths=[0.8*inch, 2*inch, 0.8*inch, 1*inch, 1*inch, 0.6*inch])
    proj_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
    ]))
    story.append(proj_table)
    
    # Build PDF
    doc.build(story)
    return filename

def export_delayed_report():
    """Export report of delayed projects only"""
    from database import Database
    db = Database()
    delayed = db.get_delayed_projects()
    
    if len(delayed) > 0:
        return export_projects_to_pdf(delayed, "laporan_projek_lewat.pdf")
    return None