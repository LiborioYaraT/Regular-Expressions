# Para encontrar direcciones ip
import re

texto = "El servidor está en 192.168.0.1 y el otro en 10.0.0.254."

enconIp = re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', texto)
print(enconIp)
