# System Designer

## 📅 21/12/2026

### Aula 1 – Introdução ao Curso – Call to Action

### Aula 2 – Aula Introdutória

## 📅 22/12/2026

### Aula 3 – Protocolos de Redes - Introdução a Protocolos

* Padrão de Comunicação
* Conjunto de regras que define formato e sequência de mensagens
* Garantem interpretação correta entre sistemas diferentes

## 📅 23/12/2026

### Aula 4 – Protocolos de Rede - Introdução ao Modelo da Camada OSI (Open Systems Interconnection)

**Modelo OSI:**

* Modelo Teórico
* Open Systems Interconnection
* International Organization for Standardization
* Padronizar as funções de sistemas de telecomunicações
* Componentes de rede e protocolos
* 7 Camadas de Abstração
* Representando uma abstração com base acadêmica

**Camadas:**

* 7 Aplicação
HTTP, HTTPS, FTP, gRPC. Websockets
* 6 Apresentação
SSL/TLS, MIME, JPEG, GIF
* 5 Sessão
RPC, SCP, SOCKS
* 4 Transporte
TCP, UDP
* 3 Rede
IPv4, IPv6
* 2 Enlace
Point-to-Point Protocol MAC Address
* 1 Fisica
Cabeamenta Fibras, WiFi

**Modelo OSI Camada 1: Física:**
* Componentes de Hardware
* Recepção de dados brutos não tratados
* Dispositivos "paupáveis"
* Meios de Entrada e Saída de Rede
* Especificações Elétricas
* Especificações Eletrônicas
* Especificações Mecânicas
* Cabos de Rede, Fibra Óptica, Wi-Fi

**Modelo OSI Camada 2: Enlace:**
* Responsável pela transferência de dados
* Transferência de dados confiável
* Dois componentes de rede adjacentes
* Corrige erros de nível físico
* Conexão direta entre dois nós
* Endereços Físicos (MAC Address)
* Ethernet, LANS, PPP (Point-to-Point)

MAC Address:
* Endereço físico do componente
* Identificação única na placa de rede (NIC)
* Compõe a camada de enlace do modelo OSI
* Atribuído pelo fabricante, para cada placa de rede

**Modelo OSI Camada 3: Rede:** 
* Controla a operação da sub-rede
* Endereçamento Lógico
* Fornecendo endereçamento lógico através de IPV4 e IPV6
* Encaminhamento de dados com base nos endereços lógicos
* Protocolo ARP
* Associando endereço físico ao lógico
* ARP, IPV4, IPV6

ARP:
* Address Resolution Protocol
* Permite traduzir endereços IP (lógicos) em endereços MAC (físicos) em uma rede local
* Faz com que a camada 3 encontre a camada 2.
* Garante que os pacotes de dados sejam enviados corretamente na rede local
* Broadcast
* ARP Reply
* Realiza Cache Consistente

**Modelo OSI Camada 4: Transporte:**
* Gerencia a transferência de dados entre sistemas finais
* Implementa Protocolos de Comunicação
* Padronização do dialeto entre componentes
* Segmentando dados em pacotes
* Controlando o fluxo de tráfego
* TCP, UDP e etc

**Modelo OSI Camada 5: Sessão:**
* Iniciar, gerenciar e finalizar conexões
* Aplicações e protocolos
* Conexões Autenticadas
* Conexões de Longa Duração
* RPC, SCP, SOCKS

**Modelo OSI -Camada 6: Apresentação:**
* Traduz dados do formato de rede
* Formato aceito pelas aplicações
* Aplicação de criptografia
* Aplicação de compressão
* Conversão de dados
* Funciona como uma "camada de tradução"
* SSL/TLS
* MIME, JPEG, GIF, PNG

**Modelo OSI -Camada 7: Aplicação:**
* Última camada
* Fornece serviços de rede para aplicações do usuário
* Camada mais próxima do usuário
* Interface entre o software de aplicação e as funções de rede
* Protocolos mais alto nível
* HTTP, HTTPS, Websockets, gRPC e etc


