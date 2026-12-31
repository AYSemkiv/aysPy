(function (Scratch) {
    'use strict';

    class aysWindow {
        getInfo() {
            return {
                id: 'window',
                name: 'Python',
                blocks: [
                    {
                        opcode: 'isWindowAvailable',
                        blockType: Scratch.BlockType.BOOLEAN,
                        text: 'aysWindow available?'
                    },
                    {
                        opcode: 'runPython',
                        blockType: Scratch.BlockType.REPORTER,
                        text: 'run Python [PYCODE]',
                        arguments: {
                            PYCODE: {
                                type: Scratch.ArgumentType.STRING,
                                defaultValue: 'Folder.list_items("/")'
                            }
                        }
                    },
                    {
                        opcode: 'runPythonCommand',
                        blockType: Scratch.BlockType.COMMAND,
                        text: 'run Python [PYCODE]',
                        arguments: {
                            PYCODE: {
                                type: Scratch.ArgumentType.STRING,
                                defaultValue: 'Folder.list_items("/")'
                            }
                        }
                    }
                ]
            };
        }

        isWindowAvailable() {
            return !!(window.pywebview && window.pywebview.api);
        }

        async executePython(code) {
            try {
                const result = await window.pywebview.api.pycode(
                    String(code)
                );

                if (result === undefined || result === null) {
                    return '';
                }

                if (typeof result === 'object') {
                    return JSON.stringify(result);
                }

                return String(result);
            } catch (error) {
                return String(error);
            }
        }

        async runPython(args) {
            return await this.executePython(args.PYCODE);
        }

        async runPythonCommand(args) {
            await this.executePython(args.PYCODE);
        }
    }

    Scratch.extensions.register(new aysWindow());
})(Scratch);