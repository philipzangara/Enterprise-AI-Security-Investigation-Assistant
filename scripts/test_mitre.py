# test_mitre.py

from src.services.mitre_service import MitreService

mitre = MitreService()

result = mitre.lookup("T1110")

assert result is not None

print(result.id)
print(result.name)
print(result.tactics)

