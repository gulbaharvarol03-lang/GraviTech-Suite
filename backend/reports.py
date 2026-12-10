"""Downloadable reports for saved simulations, not hardware measurements."""
import csv
import io
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.graphics.shapes import Drawing, Rect, String

def records(data):
    for r in data["experiments"]:
        i, s = r["inputs"], r["summary"]
        yield [r["id"], r["created_at"], i["planet"], i["mass_kg"], i["thrust_newtons"], i["initial_altitude_m"], i["initial_velocity_m_s"], i["duration_s"], i["step_s"], s["net_acceleration_m_s2"], s["final_point"]["altitude_m"], s["final_point"]["velocity_m_s"], s["landed"]]

HEAD = ["ID", "UTC", "Planet", "Mass kg", "Force N", "Initial h m", "Initial v m/s", "Duration s", "Step s", "Accel m/s2", "Final h m", "Final v m/s", "Landed"]

def csv_report(data):
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(HEAD)
    writer.writerows(records(data))
    return stream.getvalue()

def pdf_report(data):
    stream = io.BytesIO()
    doc = SimpleDocTemplate(stream, pagesize=landscape(A4), leftMargin=30, rightMargin=30, topMargin=30, bottomMargin=30)
    styles = getSampleStyleSheet()
    story = [Paragraph("GRAVITECH | Research report", styles["Title"]), Paragraph("Simulated data only. Constant-force vertical motion; no validated antigravity or hardware claims. Scope: latest 100 saved experiments, filtered.", styles["BodyText"]), Spacer(1,12), Paragraph(f'Experiments: {data["count"]} | Ground contacts: {data["landed_count"]}', styles["Heading2"])]
    def table(rows):
        t = Table(rows, repeatRows=1)
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#16394a")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTSIZE",(0,0),(-1,-1),7),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#eaf2f5")]),("VALIGN",(0,0),(-1,-1),"TOP")]))
        return t
    fmt = lambda v: f"{v:.3g}" if isinstance(v,float) else str(v)
    stats = [["Metric","Mean","Median","Min","Max","Population SD"]]
    for k,v in data["metrics"].items():
        if v: stats.append([k]+[fmt(v[x]) for x in ("mean","median","min","max","std")])
    story += [table(stats),Spacer(1,12)]
    subset = data["experiments"][:10]
    if subset:
        d = Drawing(600, 25+18*len(subset))
        d.add(String(0, d.height-12, "Final altitude (m) - latest 10 selected experiments", fontSize=10))
        maximum = max(1, *(r["summary"]["final_point"]["altitude_m"] for r in subset))
        for j,r in enumerate(subset):
            v = r["summary"]["final_point"]["altitude_m"]
            y = d.height-32-j*18
            d.add(String(0,y,str(r["id"]),fontSize=8))
            d.add(Rect(45,y,400*v/maximum,9,fillColor=colors.HexColor("#0891b2"),strokeColor=None))
            d.add(String(455,y,fmt(v),fontSize=8))
        story += [d,Spacer(1,12)]
    story += [Paragraph("Experiment parameters and results",styles["Heading2"]),table([HEAD]+[[fmt(v) for v in row] for row in records(data)])]
    doc.build(story)
    return stream.getvalue()
