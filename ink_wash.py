# -*- coding: utf-8 -*-
# Enhanced Ink Wash Style Plugin with Shadow Diffusion for PyMOL 1.x
from pymol import cmd
import tkinter as tk
from tkinter import ttk

def ink_wash_style():
    """Apply ink wash style rendering settings with shadow diffusion"""
    try:
        dialog = InkWashDialog()
        dialog.mainloop()
    except Exception as e:
        print(f"Error creating dialog: {e}")

def apply_ink_wash_settings(ink_intensity, wash_intensity, line_strength, paper_texture, 
                           shadow_darkness, shadow_lightness, roundness, shadow_diffusion):
    """Apply ink wash effect settings with enhanced shadow diffusion"""
    try:
        # 1. Basic rendering settings
        cmd.set("cartoon_oval_length", 1.3 + roundness * 0.7)
        cmd.set("cartoon_oval_width", 0.2 + line_strength * 0.15 + roundness * 0.12)
        
        # Enable smooth rendering
        cmd.set("cartoon_smooth_loops", 1)
        cmd.set("cartoon_flat_sheets", 0)
        
        # Ray tracing settings
        cmd.set("ray_trace_mode", 1)
        
        # Ink color for outline
        ink_color = [0.12 + ink_intensity * 0.08, 0.12 + ink_intensity * 0.08, 0.12 + ink_intensity * 0.08]
        
        # 2. Enhanced lighting for shadow diffusion
        # Base lighting with diffusion control
        ambient_base = 0.6 + wash_intensity * 0.3
        direct_base = 0.1 + (1 - wash_intensity) * 0.25
        
        # Shadow diffusion parameters
        shadow_strength = 0.4 + shadow_darkness * 0.5
        highlight_strength = 0.3 + shadow_lightness * 0.4
        
        # Diffusion effect
        diffusion_factor = 0.5 + shadow_diffusion * 1.0
        
        # Apply diffusion to lighting
        ambient_final = ambient_base * (1.0 + highlight_strength * 0.4 * diffusion_factor)
        direct_final = direct_base * (1.0 + shadow_strength * 0.6 / max(0.1, diffusion_factor))
        
        # Enhanced shadow settings
        cmd.set("ambient", ambient_final)
        cmd.set("direct", direct_final)
        cmd.set("specular", 0)
        cmd.set("reflect", 0)
        
        # 3. Shadow-specific settings - using available PyMOL parameters
        cmd.set("ray_shadows", 1)
        
        # Use available shadow parameters in PyMOL
        try:
            # Try to set shadow parameters if they exist
            cmd.set("ray_shadow", 1)  # Enable shadows
            cmd.set("ray_shadow_decay_factor", 0.1 + shadow_diffusion * 0.3)  # Shadow decay
            cmd.set("ray_shadow_factor", 0.3 + shadow_darkness * 0.5)  # Shadow intensity
        except:
            pass  # Some parameters might not exist in all PyMOL versions
        
        # Enhanced anti-aliasing
        cmd.set("antialias", 2)
        cmd.set("depth_cue", 0)
        
        # 4. Material properties
        cmd.set("shininess", 5 + paper_texture * 15)
        
        # 5. Rendering quality
        cmd.set("ray_trace_frames", min(10, 3 + int(shadow_diffusion * 3) + int(roundness * 2)))
        
        # Set background to white for ink wash effect
        cmd.bg_color("white")
        


        try:
            cmd.set("fog", 1) 
            cmd.set("fog_color", [0.8, 0.8, 0.8]) 
            cmd.set("fog_start", 0.6 - shadow_diffusion * 0.2)
            cmd.set("fog_end", 0.9)
            
            extreme_direct = direct_final * (1.8 + shadow_darkness * 0.8)
            cmd.set("direct", extreme_direct)
            
            extreme_ambient = ambient_final * (0.5 - shadow_darkness * 0.1)
            cmd.set("ambient", extreme_ambient)
            
            cmd.set("specular", 0.2) 
            cmd.set("shininess", 15)  
            
            cmd.set("ray_shadows", 1)
            try:
                cmd.set("shadow", 0.6 + shadow_darkness * 0.4)  
                cmd.set("shadow_power", 2.0 + shadow_darkness * 1.0)  
                cmd.set("shadow_softness", 0.2) 
            except:
                pass
            
            try:
                cmd.set("ambient_occlusion_mode", 1)
                cmd.set("ambient_occlusion_scale", 35.0 + shadow_darkness * 15.0)  
                cmd.set("ambient_occlusion_bias", 0.3 + shadow_darkness * 0.3)    
                cmd.set("ambient_occlusion_smooth", 3) 
            except:
                pass
            
            cmd.set("fog_start", 0.7 - shadow_diffusion * 0.15) 
            cmd.set("fog_end", 0.85 + shadow_diffusion * 0.05)   
            
            try:
                cmd.set("contrast", 1.2 + shadow_darkness * 0.4)  
            except:
                pass
            
            try:
                cmd.set("surface_roughness", 0.8 + shadow_darkness * 0.3) 
                cmd.set("light_count", 1) 
            except:
                pass
                        
        except:
            cmd.set("direct", direct_final * 2.0)
            cmd.set("ambient", ambient_final * 0.4)
            cmd.set("specular", 0.1)
            cmd.set("ray_shadows", 1)
        cmd.set("specular", 0.1)
        cmd.set("shininess", 8) 
        
        print("Ink wash style with shadow diffusion applied!")
        
        print("Ink wash style with shadow diffusion applied!")
        print(f"- Shadow darkness: {shadow_darkness:.2f}")
        print(f"- Shadow diffusion: {shadow_diffusion:.2f}")
        print(f"- Ambient light: {ambient_final:.2f}")
        print(f"- Direct light: {direct_final:.2f}")
        
        # Render with reasonable size
        cmd.ray(1200, 1200)
        print("Rendering complete!")
        
    except Exception as e:
        print(f"Error applying settings: {e}")

class InkWashDialog(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ink Wash Style with Shadow Diffusion")
        self.geometry("500x750")
        self.minsize(480, 700)
        self.vars = {}
        self.build_ui()
        
    def build_ui(self):
        try:
            # Main frame with scrollbar
            main_frame = tk.Frame(self)
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Canvas with scrollbar
            canvas = tk.Canvas(main_frame)
            scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
            scrollable_frame = ttk.Frame(canvas)
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
            )
            
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            # Shadow Diffusion control section
            diffusion_frame = tk.LabelFrame(scrollable_frame, text="Shadow Diffusion Control", font=("Arial", 10))
            diffusion_frame.pack(fill=tk.X, pady=5, padx=5)
            
            tk.Label(diffusion_frame, text="Shadow diffusion (spread intensity):").pack(anchor="w")
            self.vars['shadow_diffusion'] = tk.DoubleVar(value=0.7)
            diffusion_scale = tk.Scale(diffusion_frame, from_=0.0, to=1.0, resolution=0.01, 
                                     orient=tk.HORIZONTAL, variable=self.vars['shadow_diffusion'],
                                     command=self.update_display, length=400)
            diffusion_scale.pack(fill=tk.X, pady=2, padx=5)
            self.diffusion_label = tk.Label(diffusion_frame, text="0.70")
            self.diffusion_label.pack()
            
            # Shadow control section
            shadow_frame = tk.LabelFrame(scrollable_frame, text="Shadow Intensity", font=("Arial", 10))
            shadow_frame.pack(fill=tk.X, pady=5, padx=5)
            
            # Shadow darkness
            tk.Label(shadow_frame, text="Shadow darkness:").pack(anchor="w")
            self.vars['shadow_dark'] = tk.DoubleVar(value=0.4)
            shadow_dark_scale = tk.Scale(shadow_frame, from_=0.0, to=1.0, resolution=0.01, 
                                       orient=tk.HORIZONTAL, variable=self.vars['shadow_dark'],
                                       command=self.update_display, length=400)
            shadow_dark_scale.pack(fill=tk.X, pady=2, padx=5)
            self.shadow_dark_label = tk.Label(shadow_frame, text="0.40")
            self.shadow_dark_label.pack()
            
            # Shadow lightness/highlights
            tk.Label(shadow_frame, text="Highlight strength:").pack(anchor="w")
            self.vars['shadow_light'] = tk.DoubleVar(value=0.3)
            shadow_light_scale = tk.Scale(shadow_frame, from_=0.0, to=1.0, resolution=0.01, 
                                        orient=tk.HORIZONTAL, variable=self.vars['shadow_light'],
                                        command=self.update_display, length=400)
            shadow_light_scale.pack(fill=tk.X, pady=2, padx=5)
            self.shadow_light_label = tk.Label(shadow_frame, text="0.30")
            self.shadow_light_label.pack()
            
            # Edge Roundness control
            roundness_frame = tk.LabelFrame(scrollable_frame, text="Edge Roundness", font=("Arial", 10))
            roundness_frame.pack(fill=tk.X, pady=5, padx=5)
            
            tk.Label(roundness_frame, text="Edge smoothness:").pack(anchor="w")
            self.vars['roundness'] = tk.DoubleVar(value=0.75)
            roundness_scale = tk.Scale(roundness_frame, from_=0.0, to=1.0, resolution=0.01, 
                                     orient=tk.HORIZONTAL, variable=self.vars['roundness'],
                                     command=self.update_display, length=400)
            roundness_scale.pack(fill=tk.X, pady=2, padx=5)
            self.roundness_label = tk.Label(roundness_frame, text="0.75")
            self.roundness_label.pack()
            
            # Ink control section
            ink_frame = tk.LabelFrame(scrollable_frame, text="Outline Control", font=("Arial", 10))
            ink_frame.pack(fill=tk.X, pady=5, padx=5)
            
            tk.Label(ink_frame, text="Outline strength:").pack(anchor="w")
            self.vars['ink'] = tk.DoubleVar(value=0.12)
            ink_scale = tk.Scale(ink_frame, from_=0.05, to=0.3, resolution=0.01, 
                               orient=tk.HORIZONTAL, variable=self.vars['ink'],
                               command=self.update_display, length=400)
            ink_scale.pack(fill=tk.X, pady=2, padx=5)
            self.ink_label = tk.Label(ink_frame, text="0.12")
            self.ink_label.pack()
            
            # Wash control section
            wash_frame = tk.LabelFrame(scrollable_frame, text="Wash Intensity", font=("Arial", 10))
            wash_frame.pack(fill=tk.X, pady=5, padx=5)
            
            tk.Label(wash_frame, text="Wash intensity:").pack(anchor="w")
            self.vars['wash'] = tk.DoubleVar(value=0.18)
            wash_scale = tk.Scale(wash_frame, from_=0.1, to=1.0, resolution=0.01, 
                                orient=tk.HORIZONTAL, variable=self.vars['wash'],
                                command=self.update_display, length=400)
            wash_scale.pack(fill=tk.X, pady=2, padx=5)
            self.wash_label = tk.Label(wash_frame, text="0.18")
            self.wash_label.pack()
            
            # Line effect section
            line_frame = tk.LabelFrame(scrollable_frame, text="Line Effect", font=("Arial", 10))
            line_frame.pack(fill=tk.X, pady=5, padx=5)
            
            tk.Label(line_frame, text="Line strength:").pack(anchor="w")
            self.vars['line'] = tk.DoubleVar(value=0.08)
            line_scale = tk.Scale(line_frame, from_=0.05, to=0.2, resolution=0.01, 
                                 orient=tk.HORIZONTAL, variable=self.vars['line'],
                                 command=self.update_display, length=400)
            line_scale.pack(fill=tk.X, pady=2, padx=5)
            self.line_label = tk.Label(line_frame, text="0.08")
            self.line_label.pack()
            
            # Paper texture section
            paper_frame = tk.LabelFrame(scrollable_frame, text="Paper Texture", font=("Arial", 10))
            paper_frame.pack(fill=tk.X, pady=5, padx=5)
            
            tk.Label(paper_frame, text="Texture intensity:").pack(anchor="w")
            self.vars['paper'] = tk.DoubleVar(value=0.05)
            paper_scale = tk.Scale(paper_frame, from_=0.0, to=0.3, resolution=0.01, 
                                  orient=tk.HORIZONTAL, variable=self.vars['paper'],
                                  command=self.update_display, length=400)
            paper_scale.pack(fill=tk.X, pady=2, padx=5)
            self.paper_label = tk.Label(paper_frame, text="0.05")
            self.paper_label.pack()
            
            # Style presets with enhanced shadow diffusion
            preset_frame = tk.LabelFrame(scrollable_frame, text="Shadow Diffusion Presets", font=("Arial", 10))
            preset_frame.pack(fill=tk.X, pady=10, padx=5)
            
            presets = [
                ("Strong Diffusion", (0.12, 0.18, 0.08, 0.05, 0.4, 0.3, 0.75, 0.9)),
                ("Soft Diffusion", (0.10, 0.22, 0.06, 0.03, 0.3, 0.4, 0.80, 0.7)),
                ("Natural Shadow", (0.08, 0.15, 0.05, 0.02, 0.35, 0.35, 0.85, 0.6)),
                ("Dramatic Shadow", (0.15, 0.25, 0.10, 0.06, 0.5, 0.2, 0.70, 0.8)),
            ]
            
            # Create preset buttons in rows
            for i in range(0, len(presets), 2):
                row_frame = tk.Frame(preset_frame)
                row_frame.pack(fill=tk.X, pady=2)
                
                for j in range(2):
                    if i + j < len(presets):
                        name, values = presets[i + j]
                        btn = tk.Button(row_frame, text=name, 
                                       command=lambda v=values, n=name: self.set_preset(v, n),
                                       width=20, height=1)
                        btn.pack(side=tk.LEFT, padx=2, expand=True, fill=tk.X)
            
            # Status display
            self.status_label = tk.Label(scrollable_frame, text="Current: Strong shadow diffusion", 
                                        fg="blue", font=("Arial", 9))
            self.status_label.pack(pady=5)
            
            # Apply button
            apply_btn = tk.Button(scrollable_frame, text="Apply Ink Wash with Shadow Diffusion", 
                                 command=self.apply_settings, 
                                 bg="#4A4A4A", fg="white",
                                 font=("Arial", 11, "bold"),
                                 height=2)
            apply_btn.pack(fill=tk.X, pady=10)
            
            # Initial display update
            self.update_display()
            
            # Mouse wheel binding for scrolling
            def _on_mousewheel(event):
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            
            canvas.bind_all("<MouseWheel>", _on_mousewheel)
            
        except Exception as e:
            print(f"Error building UI: {e}")
        
    def set_preset(self, values, name):
        """Apply preset values"""
        try:
            ink, wash, line, paper, dark, light, roundness, diffusion = values
            self.vars['ink'].set(ink)
            self.vars['wash'].set(wash)
            self.vars['line'].set(line)
            self.vars['paper'].set(paper)
            self.vars['shadow_dark'].set(dark)
            self.vars['shadow_light'].set(light)
            self.vars['roundness'].set(roundness)
            self.vars['shadow_diffusion'].set(diffusion)
            
            # Update all value labels
            self.ink_label.config(text=f"{ink:.2f}")
            self.wash_label.config(text=f"{wash:.2f}")
            self.roundness_label.config(text=f"{roundness:.2f}")
            self.shadow_dark_label.config(text=f"{dark:.2f}")
            self.shadow_light_label.config(text=f"{light:.2f}")
            self.line_label.config(text=f"{line:.2f}")
            self.paper_label.config(text=f"{paper:.2f}")
            self.diffusion_label.config(text=f"{diffusion:.2f}")
            
            self.status_label.config(text=f"Current: {name}")
        except Exception as e:
            print(f"Error setting preset: {e}")
        
    def update_display(self, event=None):
        """Update status display with current values"""
        try:
            # Update all value labels
            self.ink_label.config(text=f"{self.vars['ink'].get():.2f}")
            self.wash_label.config(text=f"{self.vars['wash'].get():.2f}")
            self.roundness_label.config(text=f"{self.vars['roundness'].get():.2f}")
            self.shadow_dark_label.config(text=f"{self.vars['shadow_dark'].get():.2f}")
            self.shadow_light_label.config(text=f"{self.vars['shadow_light'].get():.2f}")
            self.line_label.config(text=f"{self.vars['line'].get():.2f}")
            self.paper_label.config(text=f"{self.vars['paper'].get():.2f}")
            self.diffusion_label.config(text=f"{self.vars['shadow_diffusion'].get():.2f}")
            
            dark = self.vars['shadow_dark'].get()
            light = self.vars['shadow_light'].get()
            diffusion = self.vars['shadow_diffusion'].get()
            roundness = self.vars['roundness'].get()
            
            # Descriptive text based on shadow settings
            shadow_text = "Soft shadow" if dark < 0.3 else "Medium shadow" if dark < 0.5 else "Strong shadow"
            diffusion_text = "Light diffusion" if diffusion < 0.4 else "Medium diffusion" if diffusion < 0.7 else "Strong diffusion"
            edge_text = "Sharp edges" if roundness < 0.4 else "Rounded edges" if roundness < 0.7 else "Soft edges"
            
            self.status_label.config(text=f"{shadow_text} | {diffusion_text} | {edge_text}")
        except Exception as e:
            print(f"Error updating display: {e}")
        
    def apply_settings(self):
        """Apply current settings to PyMOL"""
        try:
            ink_val = self.vars['ink'].get()
            wash_val = self.vars['wash'].get()
            line_val = self.vars['line'].get()
            paper_val = self.vars['paper'].get()
            dark_val = self.vars['shadow_dark'].get()
            light_val = self.vars['shadow_light'].get()
            roundness_val = self.vars['roundness'].get()
            diffusion_val = self.vars['shadow_diffusion'].get()
            
            apply_ink_wash_settings(ink_val, wash_val, line_val, paper_val, dark_val, light_val, roundness_val, diffusion_val)
            self.destroy()
        except Exception as e:
            print(f"Error applying settings: {e}")

# Register command with PyMOL
cmd.extend("ink_wash", ink_wash_style)

# Quick apply styles with shadow diffusion
def diffuse_shadow_style():
    """Apply style with strong shadow diffusion"""
    apply_ink_wash_settings(0.12, 0.18, 0.08, 0.05, 0.4, 0.3, 0.75, 0.9)
    print("Strong shadow diffusion style applied!")

cmd.extend("diffuse_shadow", diffuse_shadow_style)

def natural_shadow_style():
    """Apply natural shadow diffusion"""
    apply_ink_wash_settings(0.10, 0.22, 0.06, 0.03, 0.3, 0.4, 0.80, 0.7)
    print("Natural shadow diffusion applied!")

cmd.extend("natural_shadow", natural_shadow_style)

def dramatic_shadow_style():
    """Apply dramatic shadow diffusion"""
    apply_ink_wash_settings(0.15, 0.25, 0.10, 0.06, 0.5, 0.2, 0.70, 0.8)
    print("Dramatic shadow diffusion applied!")

cmd.extend("dramatic_shadow", dramatic_shadow_style)

# Simple ink wash style for quick use
def simple_ink_wash():
    """Apply simple ink wash style"""
    apply_ink_wash_settings(0.12, 0.18, 0.08, 0.05, 0.4, 0.3, 0.75, 0.7)
    print("Simple ink wash style applied!")

cmd.extend("simple_ink_wash", simple_ink_wash)

print("Ink Wash Style Plugin loaded successfully!")
print("Available commands: ink_wash, diffuse_shadow, natural_shadow, dramatic_shadow, simple_ink_wash")