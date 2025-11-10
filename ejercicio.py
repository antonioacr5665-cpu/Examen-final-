import os
import datetime

class SistemaWifiInteractivo:
    def __init__(self):
        self.dispositivos = []
        self.conexiones_activas = []
        self.limite_conexiones = 3
        self.alertas = []
        
        # Datos de ejemplo para pruebas
        self._cargar_datos_ejemplo()
    
    def _cargar_datos_ejemplo(self):
        """Carga algunos datos de ejemplo para probar el sistema"""
        dispositivos_ejemplo = [
            {'mac': 'AA:BB:CC:11:22:33', 'ip': '192.168.1.10', 'usuario': 'juan.perez', 'departamento': 'TI'},
            {'mac': 'DD:EE:FF:44:55:66', 'ip': '192.168.1.11', 'usuario': 'maria.garcia', 'departamento': 'Ventas'},
            {'mac': '11:22:33:AA:BB:CC', 'ip': '192.168.1.12', 'usuario': 'carlos.lopez', 'departamento': 'Marketing'}
        ]
        self.dispositivos.extend(dispositivos_ejemplo)
    
    def limpiar_pantalla(self):
        """Limpia la pantalla de la consola"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pausar(self):
        """Pausa la ejecución hasta que el usuario presione Enter"""
        input("\nPresione Enter para continuar...")
    
    def mostrar_encabezado(self, titulo):
        """Muestra un encabezado con título"""
        self.limpiar_pantalla()
       
        print("  SISTEMA DE CONTROL WIFI - v2.0 ")
        print(f" {titulo:^60} ")
        print(f"Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}")
        print(f"Stats: {len(self.dispositivos)} dispositivos | {len(self.conexiones_activas)} conexiones")
        print()
    
    def menu_principal(self):
        """Menú principal del sistema"""
        while True:
            self.mostrar_encabezado("MENÚ PRINCIPAL")
            
            print("¿Qué acción desea realizar?")
            print("1.  Registrar nuevo dispositivo          ")
            print("2.  Verificar acceso a la red            ")
            print("3.  Gestionar conexiones activas         ")
            print("4.  Listar dispositivos registrados      ")
            print("5.  Configurar límites                   ")
            print("6.  Ver reportes del sistema             ")
            print("7.  Monitor de seguridad                 ")
            print("8.  Salir del sistema                    ")
            
            opcion = input("\nSeleccione una opción (1-8): ").strip()
            
            if opcion == '1':
                self.registrar_dispositivo()
            elif opcion == '2':
                self.verificar_acceso()
            elif opcion == '3':
                self.gestionar_conexiones()
            elif opcion == '4':
                self.listar_dispositivos()
            elif opcion == '5':
                self.configurar_limites()
            elif opcion == '6':
                self.mostrar_reportes()
            elif opcion == '7':
                self.monitor_seguridad()
            elif opcion == '8':
                self.salir_sistema()
                break
            else:
                print("\n Opción no válida. Por favor seleccione 1-8.")
                self.pausar()
    
    def registrar_dispositivo(self):
        """Registra un nuevo dispositivo de forma interactiva"""
        self.mostrar_encabezado("REGISTRAR NUEVO DISPOSITIVO")
        
        print("Complete la información del dispositivo:")
        print("─" * 50)
        
        # Solicitar 
        while True:
            mac = input("\n Dirección MAC (formato AA:BB:CC:DD:EE:FF): ").upper().strip()
            if self.validar_mac(mac):
                if not self.mac_existente(mac):
                    break
                else:
                    print("Esta MAC ya está registrada en el sistema.")
            else:
                print("Formato de MAC inválido. Use el formato correcto.")
        
        ip = input(" Dirección IP: ").strip()
        usuario = input(" Nombre de usuario: ").strip()
        departamento = input(" Departamento: ").strip()
        observaciones = input(" Observaciones (opcional): ").strip()
        
      
        self.mostrar_encabezado("CONFIRMAR REGISTRO")
        print("Dispositivos a registrar:")
        print("─" * 40)
        print(f" MAC: {mac}")
        print(f" IP: {ip}")
        print(f" Usuario: {usuario}")
        print(f" Departamento: {departamento}")
        print(f" Observaciones: {observaciones}")
        print("─" * 40)
        
        confirmar = input("\n¿Confirma el registro de este dispositivo? (S/N): ").upper()
        
        if confirmar == 'S':
            nuevo_dispositivo = {
                'mac': mac,
                'ip': ip,
                'usuario': usuario,
                'departamento': departamento,
                'observaciones': observaciones,
                'fecha_registro': datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
            }
            self.dispositivos.append(nuevo_dispositivo)
            print("\n ¡Dispositivo registrado exitosamente!")
        else:
            print("\n Registro cancelado.")
        
        self.pausar()
    
    def verificar_acceso(self):
        """Verifica el acceso de un dispositivo a la red"""
        self.mostrar_encabezado("VERIFICAR ACCESO A LA RED")
        
        print("Ingrese los datos del dispositivo que solicita acceso:")
        print("─" * 50)
        
        mac = input("\n Dirección MAC del dispositivo: ").upper().strip()
        ip = input(" Dirección IP detectada: ").strip()
        
        print(f"\n Verificando acceso para MAC: {mac}...")
        
        # Buscar dispositivo
        dispositivo = self.buscar_dispositivo(mac)
        
        if not dispositivo:
            # Dispositivo no autorizado
            self.registrar_alerta("ACCESO NO AUTORIZADO", 
                                f"Intento de conexión desde MAC no registrada: {mac}", 
                                ip, "ALTA")
            print("\n ACCESO DENEGADO")
            print(" Motivo: Dispositivo no autorizado")
            print(" Se ha generado una alerta de seguridad")
            self.pausar()
            return
        
        # Verificar límite de conexiones
        conexiones_actuales = self.contar_conexiones_usuario(dispositivo['usuario'])
        
        if conexiones_actuales >= self.limite_conexiones:
            self.registrar_alerta("LÍMITE EXCEDIDO",
                                f"Usuario {dispositivo['usuario']} excedió el límite de conexiones",
                                ip, "MEDIA")
            print("\n ACCESO DENEGADO")
            print(f" Motivo: Límite de conexiones excedido")
            print(f" Conexiones actuales: {conexiones_actuales}/{self.limite_conexiones}")
            self.pausar()
            return
        
        # Permitir acceso
        nueva_conexion = {
            'mac': mac,
            'ip': ip,
            'usuario': dispositivo['usuario'],
            'departamento': dispositivo['departamento'],
            'fecha_conexion': datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
        }
        
        self.conexiones_activas.append(nueva_conexion)
        
        print("\n ACCESO PERMITIDO")
        print(f" Usuario: {dispositivo['usuario']}")
        print(f" Departamento: {dispositivo['departamento']}")
        print(f" Conexiones activas: {conexiones_actuales + 1}/{self.limite_conexiones}")
        print(f" Hora de conexión: {nueva_conexion['fecha_conexion']}")
        
        self.pausar()
    
    def gestionar_conexiones(self):
        """Gestiona las conexiones activas"""
        self.mostrar_encabezado("GESTIONAR CONEXIONES ACTIVAS")
        
        if not self.conexiones_activas:
            print(" No hay conexiones activas en este momento.")
            self.pausar()
            return
        
        print(f" Conexiones activas actualmente: {len(self.conexiones_activas)}")
        print("─" * 60)
        
        for i, conexion in enumerate(self.conexiones_activas, 1):
            print(f"{i}. {conexion['usuario']} ({conexion['departamento']})")
            print(f"    MAC: {conexion['mac']} |  IP: {conexion['ip']}")
            print(f"    Conectado: {conexion['fecha_conexion']}")
            print()
        
        print("\n¿Qué acción desea realizar?")
        print("1.  Desconectar un dispositivo")
        print("2.  Volver al menú principal")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == '1':
            try:
                numero = int(input("Número del dispositivo a desconectar: "))
                if 1 <= numero <= len(self.conexiones_activas):
                    dispositivo_desconectado = self.conexiones_activas.pop(numero - 1)
                    print(f"\n Dispositivo {dispositivo_desconectado['mac']} desconectado")
                else:
                    print("\n Número de dispositivo inválido")
            except ValueError:
                print("\n Error: Debe ingresar un número válido")
        
        self.pausar()
    
    def listar_dispositivos(self):
        """Lista todos los dispositivos registrados"""
        self.mostrar_encabezado("DISPOSITIVOS REGISTRADOS")
        
        if not self.dispositivos:
            print(" No hay dispositivos registrados en el sistema.")
            self.pausar()
            return
        
        print(f" Total de dispositivos: {len(self.dispositivos)}")
        print("─" * 70)
        
        for i, dispositivo in enumerate(self.dispositivos, 1):
            conexiones = self.contar_conexiones_usuario(dispositivo['usuario'])
            
            print(f"{i}.  {dispositivo['usuario']} - 🏢 {dispositivo['departamento']}")
            print(f"    MAC: {dispositivo['mac']}")
            print(f"    IP: {dispositivo['ip']}")
            print(f"    Registrado: {dispositivo['fecha_registro']}")
            print(f"    Conexiones: {conexiones}/{self.limite_conexiones}")
            
            if dispositivo.get('observaciones'):
                print(f"    Observaciones: {dispositivo['observaciones']}")
            print()
        
        self.pausar()
    
    def configurar_limites(self):
        """Configura los límites del sistema"""
        self.mostrar_encabezado("CONFIGURAR LÍMITES")
        
        print(f" Límite actual: {self.limite_conexiones} conexiones por usuario")
        print("\n Este límite controla cuántas conexiones simultáneas puede tener")
        print("   un mismo usuario en la red WiFi corporativa.")
        print("\n  Valores recomendados: 2-5 conexiones por usuario")
        
        try:
            nuevo_limite = int(input("\nIngrese el nuevo límite (1-10): "))
            if 1 <= nuevo_limite <= 10:
                self.limite_conexiones = nuevo_limite
                print(f"\n Límite actualizado a {nuevo_limite} conexiones por usuario")
            else:
                print("\n El límite debe estar entre 1 y 10")
        except ValueError:
            print("\n Error: Debe ingresar un número válido")
        
        self.pausar()
    
    def mostrar_reportes(self):
        """Muestra reportes del sistema"""
        self.mostrar_encabezado("REPORTES DEL SISTEMA")
        
        print(" ESTADÍSTICAS GENERALES:")
        print(f" Dispositivos registrados: {len(self.dispositivos):>8} ")
        print(f" Conexiones activas: {len(self.conexiones_activas):>11} ")
        print(f" Límite por usuario: {self.limite_conexiones:>11} ")
        print(f" Alertas registradas: {len(self.alertas):>11} ")
        
        
        print("\n CONEXIONES ACTIVAS:")
        if self.conexiones_activas:
            for conexion in self.conexiones_activas:
                print(f"   • {conexion['usuario']} - {conexion['ip']}")
        else:
            print("   No hay conexiones activas")
        
        print("\n DISTRIBUCIÓN POR DEPARTAMENTO:")
        departamentos = {}
        for dispositivo in self.dispositivos:
            depto = dispositivo['departamento']
            departamentos[depto] = departamentos.get(depto, 0) + 1
        
        for depto, cantidad in departamentos.items():
            print(f"   • {depto}: {cantidad} dispositivos")
        
        self.pausar()
    
    def monitor_seguridad(self):
        """Muestra el monitor de seguridad"""
        self.mostrar_encabezado("MONITOR DE SEGURIDAD")
        
        if not self.alertas:
            print(" Estado del sistema: NORMAL")
            print(" No hay alertas de seguridad registradas.")
        else:
            print(f" Total de alertas: {len(self.alertas)}")
            print("Últimas alertas registradas:")
            print("─" * 70)
            
            for alerta in self.alertas[-5:]:  
                print(f" {alerta['fecha']}")
                print(f"   Tipo: {alerta['tipo']}")
                print(f"   IP: {alerta['ip']}")
                print(f"   Nivel: {alerta['nivel']}")
                print(f"   Detalle: {alerta['detalle']}")
                print()
        
        self.pausar()
    
    def salir_sistema(self):
        """Sale del sistema"""
        self.mostrar_encabezado("SALIENDO DEL SISTEMA")
        print(" Guardando configuración...")
        print(" ¡Hasta pronto!")
        print("\nGracias por usar el Sistema de Control de Accesos WiFi")
    
    def validar_mac(self, mac):
        """Valida el formato de una dirección MAC"""
        import re
        patron = r'^([0-9A-F]{2}[:-]){5}([0-9A-F]{2})$'
        return re.match(patron, mac) is not None
    
    def mac_existente(self, mac):
        """Verifica si una MAC ya está registrada"""
        return any(disp['mac'] == mac for disp in self.dispositivos)
    
    def buscar_dispositivo(self, mac):
        """Busca un dispositivo por su MAC"""
        for dispositivo in self.dispositivos:
            if dispositivo['mac'] == mac:
                return dispositivo
        return None
    
    def contar_conexiones_usuario(self, usuario):
        """Cuenta las conexiones activas de un usuario"""
        return sum(1 for conexion in self.conexiones_activas 
                  if conexion['usuario'] == usuario)
    
    def registrar_alerta(self, tipo, detalle, ip, nivel):
        """Registra una alerta de seguridad"""
        alerta = {
            'tipo': tipo,
            'detalle': detalle,
            'ip': ip,
            'nivel': nivel,
            'fecha': datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
        }
        self.alertas.append(alerta)

def main():
    print("Iniciando Sistema Interactivo de Control WiFi...")
    sistema = SistemaWifiInteractivo()
    sistema.menu_principal()

if __name__ == "__main__":
    main()