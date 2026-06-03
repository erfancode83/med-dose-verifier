import click
from .models.patient import PatientContext
from .verify import verify_dose

@click.group()
def main():
    """MedDose CLI - Medication dosage verification tool"""
    pass

@main.command()
@click.option("--drug", required=True, help="Drug name (e.g., vancomycin)")
@click.option("--prescribed-dose", type=float, required=True, help="Prescribed dose by doctor (mg)")
@click.option("--weight-kg", type=float, required=True, help="Patient weight (kg)")
@click.option("--age", type=float, required=True, help="Patient age (years)")
@click.option("--gender", default="male", type=click.Choice(["male", "female"]), help="Patient gender")
@click.option("--indication", required=True, help="Medical condition (e.g., meningitis)")
def verify(drug, prescribed_dose, weight_kg, age, gender, indication):
    """Verify if the prescribed medication dose is correct"""
    
    try:
        patient = PatientContext(
            age_years=age,
            weight_kg=weight_kg,
            gender=gender
        )
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        return
    
    result = verify_dose(drug, prescribed_dose, patient, indication)
    click.echo(result["message"])

if __name__ == "__main__":
    main()