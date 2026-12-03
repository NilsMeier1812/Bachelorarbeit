# V1 Code-Vergleich Simulation / Realbetrieb

Commit `6a8c4a196d3084cc2889b9983155c72a47c4e97d`, erzeugt 2026-12-03T14:40:36.

## Abfragen der Betriebsart (ohne Tests)

| Datei | Zeile | Funktion | Art der Abfrage | Wirkung | Unterschied |
|---|---|---|---|---|---|
| g1pilot/manipulation/arm_controller.py | 995 | ArmController._init_robot_interface | DDS-Start init_dds() | Aufruf (Seiteneffekt) | DDS + nur real: Gains, Rampen und Tempo auf sichere Real-Grenzen begrenzen |
| g1pilot/manipulation/arm_controller.py | 1031 | ArmController._init_robot_interface | Abfrage is_sim_mode() | Verzweigung: Real-Zweig -> self._apply_real_safety_limits() | DDS + nur real: Gains, Rampen und Tempo auf sichere Real-Grenzen begrenzen |
| g1pilot/manipulation/arm_controller.py | 1162 | ArmController._init_waist_hold | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig -> if self.use_robot and not is_sim_mode(): | Nur real: Taillen-Halten (WaistHold) bei arm_sdk-Gewicht > 0; Sim: Taille fuehrt loco_sim |
| g1pilot/manipulation/arm_controller.py | 1163 | ArmController._init_waist_hold | Abfrage is_sim_mode() | Verzweigung: Real-Zweig -> self.get_logger().warn("waist_hold=false: Taille ist bei arm_sdk-Gewicht > 0 " | Nur real: Taillen-Halten (WaistHold) bei arm_sdk-Gewicht > 0; Sim: Taille fuehrt loco_sim |
| g1pilot/manipulation/arm_controller.py | 1469 | ArmController.shutdown_release | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig -> return | Nur real: bei Programmende Arme zurueckfahren und arm_sdk-Gewicht 1->0 rampen |
| g1pilot/manipulation/arm_controller.py | 1895 | ArmController._on_emergency_stop | Abfrage is_sim_mode() | Verzweigung: Real-Zweig (mit else) -> self._wyaw.reset(float(self._waist.q_cmd[k])) | NOT-HALT: real Taillen-Yaw auf das kommandierte Ziel einfrieren, Sim auf den Messwert |
| g1pilot/manipulation/arm_controller.py | 2008 | ArmController._waist_yaw_owner | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig -> return True | Hueftdrehung: Sim kommandiert immer (loco_sim), real nur mit aktivem WaistHold |
| g1pilot/manipulation/arm_controller.py | 2020 | ArmController._waist_yaw_block_reason | Abfrage is_sim_mode() | Verzweigung: Real-Zweig -> return "Arme werden noch uebernommen" | Hueftdrehung: real zusaetzlich gesperrt, solange die Arme noch uebernommen werden |
| g1pilot/manipulation/arm_controller.py | 2036 | ArmController._waist_yaw_can_center | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig -> return True | Hueftdrehung zur Mitte: Sim immer, real nur solange arm_sdk die Taille haelt |
| g1pilot/manipulation/arm_controller.py | 2100 | ArmController._apply_waist_yaw_target | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig -> return | Hueftdrehung: nur real in das Halteziel der Taille schreiben |
| g1pilot/manipulation/arm_controller.py | 2157 | ArmController._waist_yaw_tick | Abfrage is_sim_mode() | Wertwahl: Sim 0.0 / Real float(self._waist.target[k]) | Hueftdrehung: Bezug 'Mitte' real = Halteziel, Sim = 0 |
| g1pilot/manipulation/arm_controller.py | 2201 | ArmController._publish_waist_state | Abfrage is_sim_mode() | Argument an bool() | Hueftdrehung: Flag sim im Status-JSON (Anzeige) |
| g1pilot/manipulation/arm_controller.py | 2448 | ArmController._on_walk_mode | Abfrage is_sim_mode() | Verzweigung: Real-Zweig -> self._abort_planned_motion("WALK gestartet (Arme bleiben)") | WALK: real bleiben die Arme exakt in ihrer Stellung (laufende Fahrt endet) |
| g1pilot/manipulation/arm_controller.py | 2496 | ArmController._report_walk_ready_onboard | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig -> return | WALK ohne Arm-Uebernahme: real sofort walk_ready, Sim nicht (Bridge haelt Null-Pose) |
| g1pilot/manipulation/arm_controller.py | 2507 | ArmController._sim_auto_enable_arms | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig -> self.get_logger().info(f"{what} (Sim): Arme nicht aktiviert -> automatisch aktivieren.") | Nur Sim: Arme automatisch uebernehmen, wenn WALK/POSE ANFAHREN sie braucht |
| g1pilot/manipulation/inspire_ftp/backends.py | 216 | MujocoContactBackend.__init__ | DDS-Start init_dds() | Aufruf (Seiteneffekt) | Inspire-Haende (Sim-Backend): DDS zur MuJoCo-Bridge |
| g1pilot/navigation/loco_client.py | 206 | G1LocoClient.__init__ | DDS-Start init_dds() | Aufruf (Seiteneffekt) | Loco-Client (real): DDS zum Onboard-Rechner |
| g1pilot/navigation/loco_sim.py | 232 | LocoSim.__init__ | DDS-Start init_dds() | Aufruf (Seiteneffekt) | loco_sim (nur Sim gestartet): DDS zur MuJoCo-Bridge |
| g1pilot/navigation/sim_localization.py | 59 | SimLocalization.__init__ | DDS-Start init_dds() | Aufruf (Seiteneffekt) | Sim-Lokalisierung (nur Sim gestartet): DDS zur MuJoCo-Bridge |
| g1pilot/state/robot_state.py | 143 | RobotState.__init__ | DDS-Start init_dds() | Aufruf (Seiteneffekt) | Roboterzustand: DDS (Sim lo/1, real NIC/0) |
| g1pilot/teleoperation/demo_gui.py | 1068 | DemoGUI.__init__ | Abfrage is_sim_mode() | Zuweisung an self.sim_mode | Demo-GUI: Sim-/Real-Oberflaeche (Titel, Startleiste, Temperatur/Akku, Sim-Knoepfe) |
| g1pilot/teleoperation/demo_gui.py | 1071 | DemoGUI.__init__ | abgeleitet ueber 'sim_mode' | Zuweisung an self.started | Demo-GUI: Sim-/Real-Oberflaeche (Titel, Startleiste, Temperatur/Akku, Sim-Knoepfe) |
| g1pilot/teleoperation/demo_gui.py | 1077 | DemoGUI.__init__ | abgeleitet ueber 'sim_mode' | Argument an default_sequence_mode() | Demo-GUI: Sim-/Real-Oberflaeche (Titel, Startleiste, Temperatur/Akku, Sim-Knoepfe) |
| g1pilot/teleoperation/demo_gui.py | 1104 | DemoGUI.__init__ | abgeleitet ueber 'sim_mode' | Wertwahl: Sim 'SIM' / Real 'REAL' | Demo-GUI: Sim-/Real-Oberflaeche (Titel, Startleiste, Temperatur/Akku, Sim-Knoepfe) |
| g1pilot/teleoperation/demo_gui.py | 1155 | DemoGUI.__init__ | abgeleitet ueber 'sim_mode' | Verzweigung: Sim-Zweig (mit else) -> QTimer.singleShot(3000, self._auto_start) | Demo-GUI: Sim-/Real-Oberflaeche (Titel, Startleiste, Temperatur/Akku, Sim-Knoepfe) |
| g1pilot/teleoperation/demo_gui.py | 1178 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Wertwahl: Sim 'G1 · SIM' / Real 'G1 · REAL' | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1189 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Wertwahl: Sim 'background:#16304f; color:#8db4fa; border:1px sol / Real 'background:#3a1d20; color:#ff8a80; border:1px sol | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1349 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Oberflaeche: setVisible | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1364 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Oberflaeche: setVisible | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1376 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Oberflaeche: setVisible | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1377 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Oberflaeche: setVisible | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1378 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Verzweigung: Sim-Zweig -> self.temp_panel.timer.stop() | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1400 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Oberflaeche: setVisible | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1402 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Oberflaeche: setVisible | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1408 | DemoGUI._build | abgeleitet ueber 'sim_mode' | Wertwahl: Sim 'Sim beenden' / Real 'Real beenden' | Demo-GUI: Startleiste/Onboard-Info/Temperatur nur real; Szene-/Roboter-Reset und Schubs nur Sim |
| g1pilot/teleoperation/demo_gui.py | 1461 | DemoGUI._refresh_info | abgeleitet ueber 'sim_mode' | Verzweigung: Real-Zweig -> age = None if n.onboard_t is None else now - n.onboard_t | Demo-GUI: Onboard-Zustand nur real; Controller-Statustext je Betriebsart |
| g1pilot/teleoperation/demo_gui.py | 1478 | DemoGUI._refresh_info | abgeleitet ueber 'sim_mode' | Zuweisung an res | Demo-GUI: Onboard-Zustand nur real; Controller-Statustext je Betriebsart |
| g1pilot/teleoperation/demo_gui.py | 1523 | DemoGUI._refresh_controller_view | abgeleitet ueber 'sim_mode' | Zuweisung an res | Bedienoberflaeche: Controller-Statustext je Betriebsart |
| g1pilot/teleoperation/demo_gui.py | 1646 | DemoGUI._refresh_walk_hint | abgeleitet ueber 'sim_mode' | Verzweigung: Sim-Zweig -> return | Demo-GUI: Hinweis auf der Kachel GEHEN (Onboard-Walk, Bodenkontakt) nur real |
| g1pilot/teleoperation/demo_gui.py | 1891 | DemoGUI.request_mode | abgeleitet ueber 'sim_mode' | Verzweigung: Sim-Zweig -> n.publish_bool(n.pub_start_balancing, True) | Moduswahl: Sim schaltet Balancieren/Gehen selbst; real nur bei Onboard-Walk und Bodenkontakt |
| g1pilot/teleoperation/demo_gui.py | 1897 | DemoGUI.request_mode | abgeleitet ueber 'sim_mode' | Verzweigung: Real-Zweig (mit else) -> if status_line.ground_contact(n.onboard) is False: | Moduswahl: Sim schaltet Balancieren/Gehen selbst; real nur bei Onboard-Walk und Bodenkontakt |
| g1pilot/teleoperation/demo_gui.py | 2521 | DemoGUI._enter_full_estop | abgeleitet ueber 'sim_mode' | Verzweigung: Sim-Zweig (mit else) -> self._status("VOLL-NOTAUS aktiv — ganzer Roboter in Damp. Danach " | VOLL-NOTAUS: Hinweistext je Betriebsart (Sim zuruecksetzen, real Aufstehen ueber Preparation -> Walk) |
| g1pilot/teleoperation/demo_gui.py | 2552 | DemoGUI._enter_estop | abgeleitet ueber 'sim_mode' | Zuweisung an self._estop_unacked | NOT-HALT: Sim quittieren per START, real erneut ueber die Startleiste starten |
| g1pilot/teleoperation/demo_gui.py | 2555 | DemoGUI._enter_estop | abgeleitet ueber 'sim_mode' | Zuweisung an self.started | NOT-HALT: Sim quittieren per START, real erneut ueber die Startleiste starten |
| g1pilot/teleoperation/demo_gui.py | 2559 | DemoGUI._enter_estop | abgeleitet ueber 'sim_mode' | Wertwahl: Sim 'Zum Fortsetzen oben einen Modus wählen.' / Real 'Rechts quittieren, dann einen Modus wählen.' | NOT-HALT: Sim quittieren per START, real erneut ueber die Startleiste starten |
| g1pilot/teleoperation/demo_gui.py | 2579 | DemoGUI._quit_clicked | abgeleitet ueber 'sim_mode' | Verzweigung: Real-Zweig -> self._quit_real_begin() | Beenden: real mit Rueckgabe der Arme an den Onboard-Regler (_quit_real_begin) |
| g1pilot/teleoperation/demo_gui.py | 2725 | main | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig (mit else) -> set_app_identity(app, "g1-demo-sim", "g1_demo_sim") | Demo-GUI: Fenster-Icon SIM blau / REAL rot |
| g1pilot/teleoperation/phone/link.py | 103 | PhoneLink.__init__ | abgeleitet ueber 'sim_mode' | Wertwahl: Sim 'G1 SIM' / Real 'G1 REAL' | Handy: Bluetooth-Name G1 SIM / G1 REAL |
| g1pilot/teleoperation/phone/link.py | 220 | PhoneLink._do_ack | abgeleitet ueber 'sim_mode' | Verzweigung: Sim-Zweig -> if not g._estop_unacked: | Handy: Quittieren nach NOT-HALT -- Sim per START, real ueber die Startleiste |
| g1pilot/teleoperation/phone/link.py | 237 | PhoneLink._do_loco | abgeleitet ueber 'sim_mode' | Verzweigung: Sim-Zweig -> return False, "Startleiste gibt es nur am echten G1." | Handy: Startleiste (Onboard-Loco-Schritte) nur real |
| g1pilot/teleoperation/phone/link.py | 392 | PhoneLink.snapshot | abgeleitet ueber 'sim_mode' | Zuweisung an st | Handy: Statusbild mit Onboard-Info/Startleiste nur real |
| g1pilot/teleoperation/phone/link.py | 395 | PhoneLink.snapshot | abgeleitet ueber 'sim_mode' | Wertwahl: Sim g._estop_unacked / Real not g.started | Handy: Statusbild mit Onboard-Info/Startleiste nur real |
| g1pilot/teleoperation/phone/link.py | 407 | PhoneLink.snapshot | abgeleitet ueber 'sim_mode' | Verzweigung: Real-Zweig -> now = time.monotonic() | Handy: Statusbild mit Onboard-Info/Startleiste nur real |
| g1pilot/teleoperation/phone/link.py | 426 | PhoneLink._pad_status | abgeleitet ueber 'sim_mode' | Zuweisung an res | Handy: Controller-Statustext je Betriebsart |
| g1pilot/teleoperation/phone/link.py | 455 | PhoneLink._temp_status | abgeleitet ueber 'sim_mode' | Verzweigung: Sim-Zweig -> return None | Handy: Temperaturen nur real |
| g1pilot/teleoperation/ps4_arm_teleop.py | 851 | main.Ps4ArmTeleop.__init__ | Abfrage is_sim_mode() | Parameter-Default je Betriebsart | Controller: Moduswechsel per Trigger real nur bei gemeldetem Onboard-Walk |
| g1pilot/teleoperation/ps4_arm_teleop.py | 1197 | main.Ps4ArmTeleop._quick_fire | Abfrage is_sim_mode() | Verzweigung: Real-Zweig -> self.get_logger().warn(f"Schnellwahl {arrows} »{name}« verworfen: Arme nicht " | Pose-Schnellwahl: real nur bei uebernommenen Armen, Sim immer |
| g1pilot/tools/sim_arm_monitor.py | 54 | main | DDS-Auswahl resolve_dds() | Zuweisung an (domain, iface) | Werkzeug: DDS-Auswahl je Betriebsart (Log) |
| g1pilot/tools/sim_arm_monitor.py | 55 | main | Abfrage is_sim_mode() | Argument an _log() | Werkzeug: DDS-Auswahl je Betriebsart (Log) |
| g1pilot/tools/sim_arm_wiggle.py | 54 | main | DDS-Auswahl resolve_dds() | Zuweisung an (domain, iface) | Werkzeug: DDS-Auswahl je Betriebsart (Log) |
| g1pilot/tools/sim_arm_wiggle.py | 55 | main | Abfrage is_sim_mode() | Argument an _log() | Werkzeug: DDS-Auswahl je Betriebsart (Log) |
| g1pilot/tools/sim_dds_check.py | 43 | main | DDS-Auswahl resolve_dds() | Zuweisung an (domain, iface) | Werkzeug: DDS-Auswahl je Betriebsart (Log) |
| g1pilot/tools/sim_dds_check.py | 44 | main | Abfrage is_sim_mode() | Argument an _log() | Werkzeug: DDS-Auswahl je Betriebsart (Log) |
| g1pilot/tools/sim_leg_hold.py | 67 | main | DDS-Auswahl resolve_dds() | Zuweisung an (domain, iface) | Werkzeug: DDS-Auswahl je Betriebsart (Log) |
| g1pilot/tools/sim_leg_hold.py | 68 | main | Abfrage is_sim_mode() | Argument an _log() | Werkzeug: DDS-Auswahl je Betriebsart (Log) |
| g1pilot/utils/common.py | 28 | is_sim_mode | Umgebungsvariable gelesen | Argument an getenv() | Definition des Schalters: G1_SIM_MODE=true -> Simulation, sonst Realbetrieb |
| g1pilot/utils/common.py | 38 | resolve_dds | Abfrage is_sim_mode() | Verzweigung: Sim-Zweig -> return SIM_DDS_DOMAIN, SIM_DDS_INTERFACE | DDS: Sim Domain 1 auf lo erzwungen, Real Domain 0 auf dem Roboter-NIC |
| g1pilot/utils/common.py | 39 | resolve_dds | DDS-Konstante | Rueckgabewert | DDS: Sim Domain 1 auf lo erzwungen, Real Domain 0 auf dem Roboter-NIC |
| g1pilot/utils/common.py | 39 | resolve_dds | DDS-Konstante | Rueckgabewert | DDS: Sim Domain 1 auf lo erzwungen, Real Domain 0 auf dem Roboter-NIC |
| g1pilot/utils/common.py | 40 | resolve_dds | DDS-Konstante | Rueckgabewert | DDS: Sim Domain 1 auf lo erzwungen, Real Domain 0 auf dem Roboter-NIC |
| g1pilot/utils/common.py | 51 | init_dds | DDS-Auswahl resolve_dds() | Zuweisung an (domain_id, dds_iface) | DDS-ChannelFactory mit der Auswahl aus resolve_dds starten |
| g1pilot/utils/common.py | 53 | init_dds | Abfrage is_sim_mode() | Argument an info() | DDS-ChannelFactory mit der Auswahl aus resolve_dds starten |
| g1pilot/utils/hand_profile.py | 47 | _sim_mode | Umgebungsvariable gelesen | Argument an get() | Hand-Profil: Helfer fuer die Betriebsart (Sim/real gleiche Profile seit b58d319) |
| g1pilot/utils/hand_profile.py | 58 | hand_profile | Abfrage-Funktion _sim_mode() | Verzweigung: Real-Zweig -> return INSPIRE | Hand-Profil: G1_HANDS leer -> Sim nach G1_INSPIRE_HANDS (rubber/inspire), real immer inspire |
| g1pilot/utils/hand_profile.py | 88 | urdf_path | Abfrage-Funktion _sim_mode() | Zuweisung an sim | Hand-Profil-URDF: Sim faellt bei fehlendem Profil auf Inspire zurueck, real Abbruch (HandProfileError) |
| g1pilot/utils/hand_profile.py | 89 | urdf_path | abgeleitet ueber 'sim' | Verzweigung: Real-Zweig -> raise HandProfileError( | Hand-Profil-URDF: Sim faellt bei fehlendem Profil auf Inspire zurueck, real Abbruch (HandProfileError) |
| g1pilot/utils/hand_profile.py | 96 | urdf_path | abgeleitet ueber 'sim' | Verzweigung: Real-Zweig -> raise HandProfileError( | Hand-Profil-URDF: Sim faellt bei fehlendem Profil auf Inspire zurueck, real Abbruch (HandProfileError) |

## G1_SIM_MODE in Shell/Compose/Make/Docker

| Datei | Zeile | Wert | Zeile im Code |
|---|---|---|---|
| docker-compose.yml | 86 | true | - G1_SIM_MODE=true          # ← Aktiviert Simulation in Python-Code |
| docker-compose.yml | 177 | false | - G1_SIM_MODE=false         # ← Echter Roboter (Unitree-DDS: Domain 0) |
| docker/Dockerfile.real | 72 | false | ENV G1_SIM_MODE=false |
| docker/Dockerfile.sim | 68 | true | ENV G1_SIM_MODE=true |
| run_sim.sh | 19 | true | G1_SIM_MODE=true docker compose --profile sim up "$@" |
| run_sim_loco.sh | 33 | true | G1_SIM_MODE=true HOLD_BASE_MODE=off SIM_LOCKSTEP=$SIM_LOCKSTEP SIM_REALTIME_FACTOR=$SIM_REALTIME_FACTOR \ |
| run_startup_grasp_loop.sh | 11 | true | export G1_SIM_MODE=true HOLD_BASE_MODE=off SIM_LOCKSTEP=1 SIM_REALTIME_FACTOR=1.0 |
| start.sh | 327 | false | export G1_SIM_MODE=false |
| start.sh | 492 | true | export G1_SIM_MODE=true |

## Launch (bringup_sim gegen bringup_real), nur Unterschiede

| Baustein | Schluessel | Sim | Real | Unterschied |
|---|---|---|---|---|
| Include manipulation_launcher.launch.py | arm_accel_limit | (Default) | os.environ.get('G1_ARM_ACCEL_LIMIT', '3.0') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | arm_velocity_limit | (Default) | os.environ.get('G1_ARM_VEL_LIMIT', '1.5') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | arm_weight_ramp_down_s | '0.0' | (Default) | nur in Sim gesetzt |
| Include manipulation_launcher.launch.py | arm_weight_ramp_up_s | '0.0' | (Default) | nur in Sim gesetzt |
| Include manipulation_launcher.launch.py | ee_velocity_limit | '0.5' | os.environ.get('G1_EE_VEL_LIMIT', '0.25') | verschieden |
| Include manipulation_launcher.launch.py | estop_waist_hold | (Default) | os.environ.get('G1_ESTOP_WAIST_HOLD', 'true') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | hand_only_settle_s | '1.5' | (Default) | nur in Sim gesetzt |
| Include manipulation_launcher.launch.py | ik_async | (Default) | 'false' if os.environ.get('G1_IK_ASYNC', '1') == '0' else 'true' | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | interface | 'lo' | interface | verschieden |
| Include manipulation_launcher.launch.py | kd_low | (Default) | '1.5' | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | kd_waist | (Default) | os.environ.get('G1_WAIST_KD', '4.0') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | kd_wrist | (Default) | '1.5' | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | kp_low | (Default) | '60.0' | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | kp_waist | (Default) | os.environ.get('G1_WAIST_KP', '150.0') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | kp_wrist | (Default) | '40.0' | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | max_tracking_error | (Default) | os.environ.get('G1_ARM_MAX_TRACKING_ERROR', '0.3') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | planned_motion_alpha | '1.0' | (Default) | nur in Sim gesetzt |
| Include manipulation_launcher.launch.py | self_collision_gate | (Default) | 'true' | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | smoothing_ref_hz | '50.0' | (Default) | nur in Sim gesetzt |
| Include manipulation_launcher.launch.py | waist_hold | (Default) | os.environ.get('G1_WAIST_HOLD', 'true') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | waist_mode | (Default) | os.environ.get('G1_WAIST_MODE', 'hold') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | waist_yaw_control | (Default) | 'false' if os.environ.get('G1_WAIST_YAW', '1') == '0' else 'true' | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | waist_yaw_limit_deg | (Default) | os.environ.get('G1_WAIST_YAW_LIMIT_DEG', '105.0') | nur in Real gesetzt |
| Include manipulation_launcher.launch.py | walk_park_arms | 'true' if park_arms else 'false' | os.environ.get('G1_WALK_PARK_ARMS', 'false') | verschieden |
| Include robot_state_launcher.launch.py | interface | 'lo' | interface | verschieden |
| Include robot_state_launcher.launch.py | rviz_config | 'nav.rviz' if enable_nav else '29dof.rviz' | (Default) | nur in Sim gesetzt |
| Include robot_state_launcher.launch.py | sim_rate_hz | '50.0' | (Default) | nur in Sim gesetzt |
| Include teleoperation_launcher.launch.py | ps4_max_speed | (Default) | ps4_max_speed | nur in Real gesetzt |
| Include teleoperation_launcher.launch.py | ps4_options_balancing | (Default) | 'false' | nur in Real gesetzt |
| Include teleoperation_launcher.launch.py | ps4_ps_estop | (Default) | ps4_ps_estop | nur in Real gesetzt |
| Include teleoperation_launcher.launch.py | ps4_speed | (Default) | ps4_speed | nur in Real gesetzt |
| Include teleoperation_launcher.launch.py | ps4_walk | 'true' if ps4_walk else 'false' | ps4_walk | verschieden |
| Include teleoperation_launcher.launch.py | ps4_walk_max_speed | (Default) | ps4_walk_max_speed | nur in Real gesetzt |
| Include teleoperation_launcher.launch.py | ps4_walk_speed | (Default) | ps4_walk_speed | nur in Real gesetzt |
| Node create_map |  | gestartet (nur wenn enable_nav) | - | nur Sim |
| Node dijkstra_planner |  | gestartet (nur wenn enable_nav) | - | nur Sim |
| Node inspire_ftp_bridge | backend | 'mujoco' | 'modbus' | verschieden |
| Node inspire_ftp_bridge | interface | 'lo' | (Default) | nur in Sim gesetzt |
| Node inspire_ftp_bridge | left_host | (Default) | left_host | nur in Real gesetzt |
| Node inspire_ftp_bridge | modbus_port | (Default) | hand_port | nur in Real gesetzt |
| Node inspire_ftp_bridge | right_host | (Default) | right_host | nur in Real gesetzt |
| Node joy_to_cmdvel |  | gestartet (nur wenn enable_nav) | - | nur Sim |
| Node loco_client |  | - | gestartet | nur Real |
| Node loco_sim |  | gestartet | - | nur Sim |
| Node map_to_world_sim_tf |  | gestartet (nur wenn enable_nav) | - | nur Sim |
| Node nav2point |  | gestartet (nur wenn enable_nav) | - | nur Sim |
| Node odom_to_base_link_real_tf |  | - | gestartet | nur Real |
| Node odom_to_base_link_sim_tf |  | gestartet (nur wenn not enable_nav) | - | nur Sim |
| Node scene_bridge |  | gestartet | - | nur Sim |
| Node sim_localization |  | gestartet (nur wenn enable_nav) | - | nur Sim |

## Container-Images, nur Unterschiede

| Kategorie | Eintrag | Sim | Real | Unterschied |
|---|---|---|---|---|
| pip | onnx | onnx | - | nur Sim |
| pip | onnxruntime | onnxruntime | - | nur Sim |
| pip | pin | pin>=3.0 | pin>=2.6 | verschieden |
| ENV | G1_SIM_MODE | true | false | verschieden |
| ENV | INTERFACE | lo | - | nur Sim |
| ENV | ROS_DOMAIN_ID | 0 | 1 | verschieden |
| ENV | UNITREE_DOMAIN_ID | 1 | 0 | verschieden |
| Image mujoco (nur Sim) | FROM | ubuntu:22.04 | - | nur Sim |
| Image mujoco (nur Sim) | apt git | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libgl1-mesa-glx | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libglib2.0-0 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libxcb-cursor0 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libxcb-icccm4 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libxcb-image0 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libxcb-keysyms1 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libxcb-render-util0 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libxcb-xinerama0 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt libxkbcommon-x11-0 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt python3 | ja | - | nur Sim |
| Image mujoco (nur Sim) | apt python3-pip | ja | - | nur Sim |
| Image mujoco (nur Sim) | pip mujoco | mujoco | - | nur Sim |
| Image mujoco (nur Sim) | pip numpy | numpy | - | nur Sim |
| Image mujoco (nur Sim) | pip pygame | pygame | - | nur Sim |
| Image mujoco (nur Sim) | ENV CYCLONEDDS_URI | file:///etc/cyclonedds.xml | - | nur Sim |
| Image mujoco (nur Sim) | ENV DEBIAN_FRONTEND | noninteractive | - | nur Sim |
| Image mujoco (nur Sim) | ENV DISPLAY | :0 | - | nur Sim |
| Image mujoco (nur Sim) | ENV MUJOCO_GL | glfw | - | nur Sim |
| Image mujoco (nur Sim) | ENV TZ | UTC | - | nur Sim |

## Konfiguration (Compose, start.sh), nur Unterschiede

| Bereich | Schluessel | Sim | Real | Unterschied |
|---|---|---|---|---|
| compose environment | G1_CONTROLLER | - | ${G1_CONTROLLER:-auto} | nur Real |
| compose environment | G1_ENABLE_NAV | ${G1_ENABLE_NAV:-0} | - | nur Sim |
| compose environment | G1_ESTOP_WAIST_HOLD | - | ${G1_ESTOP_WAIST_HOLD:-true} | nur Real |
| compose environment | G1_GROUND_CHECK | - | ${G1_GROUND_CHECK:-knee_load} | nur Real |
| compose environment | G1_HANDS | ${G1_HANDS:-} | ${G1_HANDS:-inspire} | verschieden |
| compose environment | G1_HAND_LEFT_HOST | - | ${G1_HAND_LEFT_HOST:-192.168.123.210} | nur Real |
| compose environment | G1_HAND_PORT | - | ${G1_HAND_PORT:-6000} | nur Real |
| compose environment | G1_HAND_RIGHT_HOST | - | ${G1_HAND_RIGHT_HOST:-192.168.123.211} | nur Real |
| compose environment | G1_KNEE_LOAD_MIN_NM | - | ${G1_KNEE_LOAD_MIN_NM:-10.0} | nur Real |
| compose environment | G1_LOCO_SERVICE | - | ${G1_LOCO_SERVICE:-sport} | nur Real |
| compose environment | G1_MAX_VX | - | ${G1_MAX_VX:-0.4} | nur Real |
| compose environment | G1_MAX_VY | - | ${G1_MAX_VY:-0.3} | nur Real |
| compose environment | G1_MAX_VYAW | - | ${G1_MAX_VYAW:-0.4} | nur Real |
| compose environment | G1_PS4_ARMS | - | ${G1_PS4_ARMS:-0} | nur Real |
| compose environment | G1_PS4_MAX_SPEED | - | ${G1_PS4_MAX_SPEED:-Normal} | nur Real |
| compose environment | G1_PS4_PS_ESTOP | - | ${G1_PS4_PS_ESTOP:-1} | nur Real |
| compose environment | G1_PS4_SPEED | - | ${G1_PS4_SPEED:-Langsam} | nur Real |
| compose environment | G1_SIM_MODE | true | false | verschieden |
| compose environment | G1_WAIST_HOLD | - | ${G1_WAIST_HOLD:-true} | nur Real |
| compose environment | G1_WAIST_KD | - | ${G1_WAIST_KD:-4.0} | nur Real |
| compose environment | G1_WAIST_KP | - | ${G1_WAIST_KP:-150.0} | nur Real |
| compose environment | G1_WAIST_MODE | - | ${G1_WAIST_MODE:-hold} | nur Real |
| compose environment | G1_WALK_FSM_ID | - | ${G1_WALK_FSM_ID:-501} | nur Real |
| compose environment | G1_WALK_PARK_ARMS | - | ${G1_WALK_PARK_ARMS:-false} | nur Real |
| compose environment | G1_WALK_POLICY | ${G1_WALK_POLICY:-g1_wholebody} | - | nur Sim |
| compose environment | G1_XBOX_PS_BUTTON | - | ${G1_XBOX_PS_BUTTON:-xbox} | nur Real |
| compose environment | JOYSTICK_NAME | - | ${JOYSTICK_NAME:-Wireless Controller} | nur Real |
| compose environment | ROBOT_INTERFACE | - | ${ROBOT_INTERFACE:-eth0} | nur Real |
| compose environment | ROS_DOMAIN_ID | 0 | 1 | verschieden |
| compose environment | SIM_LOCKSTEP | ${SIM_LOCKSTEP:-1} | - | nur Sim |
| compose environment | SIM_REALTIME_FACTOR | ${SIM_REALTIME_FACTOR:-1.0} | - | nur Sim |
| compose environment | SIM_SCENE_PORT | ${SIM_SCENE_PORT:-47902} | - | nur Sim |
| compose environment | USE_RVIZ | ${USE_RVIZ:-false} | ${USE_RVIZ:-true} | verschieden |
| compose volumes | ../unitree_mujoco/scene_editor/meshes:/scene_meshes:ro | ja | - | nur Sim |
| compose volumes | ../unitree_mujoco/unitree_robots/g1:/unitree_mujoco/unitree_robots/g1:ro | ja | - | nur Sim |
| compose volumes | /dev/input:/dev/input | - | ja | nur Real |
| compose image | image | g1pilot-sim:v1.1.0 | g1pilot-real:v1.2.0 | verschieden |
| compose privileged | privileged | - | True | nur Real |
| compose security_opt | security_opt | ['apparmor=${G1_SIM_APPARMOR:-docker-default}'] | - | nur Sim |
| compose stop_grace_period | stop_grace_period | - | 20s | nur Real |
| compose depends_on | depends_on | ['mujoco-sim'] | - | nur Sim |
| compose profiles | profiles | ['sim'] | ['real'] | verschieden |
| compose command | command | bash -c "cd /ros2_ws && source /opt/ros/humble/setup.bash && source /ros2_ws/install/setup.bash && colcon build --packages-select g1pilot --symlink-install && source /ros2_ws/install/setup.bash && ros2 launch g1pilot bringup_sim.launch.py" | bash -c "cd /ros2_ws && source /opt/ros/humble/setup.bash && source /ros2_ws/install/setup.bash && colcon build --packages-select g1pilot --symlink-install && source /ros2_ws/install/setup.bash && exec ros2 launch g1pilot bringup_real.launch.py" | verschieden |
| compose Dienst | mujoco-sim | Dienst laeuft (g1pilot-mujoco:v1.0) | - | nur Sim |
| compose Override | docker-compose.gpu.yml -> mujoco-sim | ja | - | nur Sim |
| compose Override | docker-compose.gpu.yml -> g1pilot-sim | ja | - | nur Sim |
| compose Override | docker-compose.nvidia.yml -> mujoco-sim | ja | - | nur Sim |
| compose Override | docker-compose.nvidia.yml -> g1pilot-sim | ja | - | nur Sim |
| compose Override | docker-compose.ps4.yml -> g1pilot-sim | ja | - | nur Sim |
| start.sh export | G1_ENABLE_NAV | "$REPLY_VALUE" | - | nur Sim |
| start.sh export | G1_HANDS | "$REPLY_VALUE" \| rubber \| "$HAND_CHOICE" | rubber \| "$HAND_CHOICE" \| inspire | verschieden |
| start.sh export | G1_HAND_LEFT_HOST | - | "${G1_HAND_LEFT_HOST:-192.168.123.210}" | nur Real |
| start.sh export | G1_HAND_RIGHT_HOST | - | "${G1_HAND_RIGHT_HOST:-192.168.123.211}" | nur Real |
| start.sh export | G1_INSPIRE_HANDS | 1 | 0 \| "$REPLY_VALUE" | verschieden |
| start.sh export | G1_SIM_MODE | true | false | verschieden |
| start.sh export | G1_WALK_POLICY | "$REPLY_VALUE" | - | nur Sim |
| start.sh export | HOLD_BASE_MODE | off | - | nur Sim |
| start.sh export | ROBOT_INTERFACE | - | "$REPLY_VALUE" | nur Real |
| start.sh export | SIM_LOCKSTEP | 1 | - | nur Sim |
| start.sh export | SIM_REALTIME_FACTOR | ${SIM_REALTIME_FACTOR:-1.0} | - | nur Sim |
| start.sh export | USE_RVIZ | true \| "$REPLY_VALUE" | "$REPLY_VALUE" | verschieden |
