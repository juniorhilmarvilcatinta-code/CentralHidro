# TODO: Dynamic 3D Turbine Visualization Updates

Breakdown of the approved plan to make the 3D turbine graph adapt to changes in salto neto and caudal values:

1. [x] Edit gui/tabs/turbina_tab.py:
   - Add event bindings to salto_neto and caudal entry fields to automatically trigger turbine selection and graph updates on input change (using <KeyRelease> event for real-time adaptation).
   - Modify the "Ver Turbina en 3D" button command to pass current tipo_turbina, salto, and caudal to a updated abrir_visualizador_3d function.
   - Ensure dimensions are calculated in on_turbina_select and made available for passing.

2. [x] Edit gui/visualizador_3d.py:
   - Add import for TurbinaSelector from core.turbina_selector.
   - Update the abrir_visualizador_3d function to accept and use parameters: tipo, salto, caudal (default to None for backward compatibility).
   - If parameters provided, calculate dimensions using selector.calcular_dimensiones_rodete(tipo, salto, caudal) and auto-select the turbine type.
   - Modify each crear_turbina_*_3d method to accept and use dynamic escala based on calculated dimensions (e.g., escala = diametro_rodete / reference_size where reference_size=1.0m).
   - For Pelton specifically, scale injector size based on diametro_inyector.
   - Add text labels in the 3D view showing input values (e.g., "Salto: X m, Caudal: Y m³/s") and key dimensions.
   - Update button commands to re-render with current parameters if available.

3. [x] Test the implementation:
   - Run the application with python main.py.
   - Change salto neto and caudal values, verify auto-updates in 2D graphs.
   - Select a turbine, open 3D view, confirm scaling (e.g., higher salto/caudal → larger model).
   - Check for errors in console; adjust scaling if visuals are disproportionate.

4. [x] Final verification and cleanup:
   - Ensure no regressions in existing functionality.
   - Update any tooltips or user messages if needed.
   - Mark all steps complete and remove/update TODO.md.
