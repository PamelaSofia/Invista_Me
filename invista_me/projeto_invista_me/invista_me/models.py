from django.db import models
from datetime import datetime

# Create your models here.
class Investimento(models.Model):
    investimento = models.TextField(max_length=255)     #campo de texto, expecificamos a propriedade do tamanho máximo para a coluna 
    valor = models.FloatField()     #valor decimal
    pago = models.BooleanField(default=False)   #verdadeiro ou falso, por 'padrão' iremos colocar que é falso
    data = models.DateField(default=datetime.now)   #colocamos um valor padrão que diz no momento em que foi registrado no banco de dados (precisando importar a biblioteca datetime)
    