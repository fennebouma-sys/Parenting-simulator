"""
Save and load system with checkpoint support
"""

import json
import os
from datetime import datetime
from typing import Dict, Optional
from pathlib import Path


class SaveSystem:
    def __init__(self, save_dir: str = "saves"):
        """Initialize save system"""
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(exist_ok=True)
        self.checkpoints = {}

    def save_game(self, game_state: Dict, save_name: str = "current", is_checkpoint: bool = False) -> bool:
        """
        Save game state to file

        Args:
            game_state: Complete game state dictionary
            save_name: Name of the save file
            is_checkpoint: Whether this is a checkpoint save

        Returns:
            True if successful
        """
        try:
            # Add metadata
            game_state["metadata"] = {
                "save_name": save_name,
                "timestamp": datetime.now().isoformat(),
                "is_checkpoint": is_checkpoint,
                "version": "1.0"
            }

            # Determine filename
            if is_checkpoint:
                filename = f"checkpoint_year_{game_state['current_year']}.json"
            else:
                filename = f"{save_name}.json"

            filepath = self.save_dir / filename

            # Write to file
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(game_state, f, indent=2, ensure_ascii=False)

            print(f"✓ Game saved: {filepath}")
            return True

        except Exception as e:
            print(f"✗ Failed to save game: {e}")
            return False

    def load_game(self, save_name: str = "current") -> Optional[Dict]:
        """
        Load game state from file

        Args:
            save_name: Name of the save file to load

        Returns:
            Game state dictionary or None if failed
        """
        try:
            filepath = self.save_dir / f"{save_name}.json"

            if not filepath.exists():
                print(f"✗ Save file not found: {filepath}")
                return None

            with open(filepath, 'r', encoding='utf-8') as f:
                game_state = json.load(f)

            print(f"✓ Game loaded: {filepath}")
            return game_state

        except Exception as e:
            print(f"✗ Failed to load game: {e}")
            return None

    def load_checkpoint(self, year: int) -> Optional[Dict]:
        """Load a checkpoint save"""
        return self.load_game(f"checkpoint_year_{year}")

    def list_saves(self) -> list:
        """List all available saves"""
        saves = []
        for filepath in self.save_dir.glob("*.json"):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    metadata = data.get("metadata", {})
                    saves.append({
                        "filename": filepath.name,
                        "save_name": metadata.get("save_name", filepath.stem),
                        "year": data.get("current_year", 0),
                        "timestamp": metadata.get("timestamp", "Unknown"),
                        "is_checkpoint": metadata.get("is_checkpoint", False)
                    })
            except Exception:
                continue

        return sorted(saves, key=lambda x: x["timestamp"], reverse=True)

    def delete_save(self, save_name: str) -> bool:
        """Delete a save file"""
        try:
            filepath = self.save_dir / f"{save_name}.json"
            if filepath.exists():
                filepath.unlink()
                print(f"✓ Deleted save: {save_name}")
                return True
            return False
        except Exception as e:
            print(f"✗ Failed to delete save: {e}")
            return False

    def create_checkpoint(self, game_state: Dict, year: int):
        """Create a checkpoint at a specific year"""
        self.save_game(game_state, f"checkpoint_year_{year}", is_checkpoint=True)
        self.checkpoints[year] = True

    def has_checkpoint(self, year: int) -> bool:
        """Check if a checkpoint exists for a year"""
        checkpoint_file = self.save_dir / f"checkpoint_year_{year}.json"
        return checkpoint_file.exists()

    def get_available_checkpoints(self) -> list:
        """Get list of available checkpoint years"""
        checkpoints = []
        for filepath in self.save_dir.glob("checkpoint_year_*.json"):
            try:
                year = int(filepath.stem.split("_")[-1])
                checkpoints.append(year)
            except ValueError:
                continue
        return sorted(checkpoints)

    def export_save(self, save_name: str, export_path: str) -> bool:
        """Export a save to a specific location"""
        try:
            source = self.save_dir / f"{save_name}.json"
            dest = Path(export_path)

            if not source.exists():
                print(f"✗ Save file not found: {save_name}")
                return False

            import shutil
            shutil.copy2(source, dest)
            print(f"✓ Save exported to: {dest}")
            return True

        except Exception as e:
            print(f"✗ Failed to export save: {e}")
            return False

    def import_save(self, import_path: str, save_name: str = None) -> bool:
        """Import a save from a specific location"""
        try:
            source = Path(import_path)

            if not source.exists():
                print(f"✗ Import file not found: {import_path}")
                return False

            if save_name is None:
                save_name = source.stem

            dest = self.save_dir / f"{save_name}.json"

            import shutil
            shutil.copy2(source, dest)
            print(f"✓ Save imported as: {save_name}")
            return True

        except Exception as e:
            print(f"✗ Failed to import save: {e}")
            return False


def create_game_state(player, relationships, choice_handler, event_manager,
                     current_year: int, game_flags: Dict) -> Dict:
    """Create a complete game state dictionary for saving"""
    return {
        "current_year": current_year,
        "player": player.to_dict(),
        "relationships": relationships.to_dict(),
        "choice_handler": choice_handler.to_dict(),
        "event_manager": event_manager.to_dict(),
        "game_flags": game_flags
    }
