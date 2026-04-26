class No:
    def __init__(self, value):
        self.value = value
        self.next = None

    def _str_(self):
        return str(self.value) #!SÓ PRA DEIXAR BONITO NO DEBUG
    
    def _repr_(self):             
        return self._str_()

class Roleta:
    def __init__(self):
        self.head = None
        self.last = None
        self.size = 0

    def inserir(self, value): # Função para inserir um valor na lista circular.
        no = No(value)
        self.size +=1
        if self.head is None:
            self.head = no
            self.last = no
            no.next = self.head
            return True
        no.next = self.head
        self.last.next = no
        self.last = no

    def remover(self, value):
        atual = self.head
        anterior = self.lastss

        if self.head is None:
            return False
                                                 
        while True:
            if atual.value == value:
                self.size -= 1
                if self.head.value == atual.value:
                    self.head = self.head.next
                    anterior.next = atual.next
                    atual.next = None
                    return True
                
                elif atual.value == self.last.value:
                    self.last = anterior
                    self.last.next = self.head
                    atual.next = None
                    return True
                
                anterior.next = atual.next
                atual.next = None
                return True
            
            atual = atual.next
            anterior = anterior.next
    
    def percusso(self, passos):
        atual = self.head

        for i in range(passos):
            atual = atual.next
        return atual.value

            
    def __str__(self):
        resultado = ""
        perc = self.head
    
        for elemento in range(self.size):
            resultado = f"{resultado + str(perc.value)}, "
            perc = perc.next
            
        return f"[{resultado[:-2]}]"
    
    def __repr__(self):             #!SÓ PRA DEIXAR BONITO NO DEBUG
        return self.__str__()
    