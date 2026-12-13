from django import forms
from .models import Evento


class EventoForm(forms.ModelForm):

    class Meta:
        model = Evento
        fields = [
            "titulo",
            "descricao",
            "categoria",
            "data",
            "horario",
        ]

        labels = {
            "titulo": "Título",
            "descricao": "Descrição",
            "categoria": "Categoria",
            "data": "Data",
            "horario": "Horário",
        }

        widgets = {
            "titulo": forms.TextInput(attrs={
                "placeholder": "Ex.: Prova de Matemática"
            }),
            "descricao": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Adicione detalhes importantes (opcional)"
            }),
            "categoria": forms.Select(),
            "data": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"}
            ),
            "horario": forms.TimeInput(
                format="%H:%M",
                attrs={"type": "time"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            widget = field.widget
            css_class = (
                "form-select"
                if isinstance(widget, forms.Select)
                else "form-control"
            )
            widget.attrs["class"] = css_class