class ExempleCondicionals:
    def mostrar(self):

        # ============================================
        # 5. CONDICIONALES
        # ============================================

        edad = 18

        if edad >= 18:
            print("Eres mayor de edad")
        elif edad >= 13:
            print("Eres adolescente")
        else:
            print("Eres menor de edad")

    def ExempleNotesAlumnat(self, nota):
        if nota >= 9:
            return "Excelente"
        elif nota >= 7:
            return "Notable"
        elif nota >= 6:
            return "Bien"
        elif nota >= 5:
            return "Suficiente"
        else:
            return "Suspendido"
        
    def ExempleSwitchCase(self, dia):
        match dia:
            case 1:
                return "Lunes"
            case 2:
                return "Martes"
            case 3:
                return "Miércoles"
            case 4:
                return "Jueves"
            case 5:
                return "Viernes"
            case 6:
                return "Sábado"
            case 7:
                return "Domingo"
            case _:
                return "Día no válido"