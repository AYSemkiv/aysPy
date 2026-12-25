
(function (Scratch) {
    'use strict';

    class PythonExtension {
        getInfo() {
            return {
                id: 'pywebview',
                name: 'Python',
                blocks: [
                    {
                        opcode: 'isPywebviewAvailable',
                        blockType: Scratch.BlockType.BOOLEAN,
                        text: 'pywebview available?'
                    },
                    {
                        opcode: 'runPython',
                        blockType: Scratch.BlockType.REPORTER,
                        text: 'run Python [PYCODE]',
                        arguments: {
                            PYCODE: {
                                type: Scratch.ArgumentType.STRING,
                                defaultValue: 'api.Folder.list_items("/")'
                            }
                        }
                    }
                ]
            };
        }

        isPywebviewAvailable() {
            return !!(window.pywebview && window.pywebview.api);
        }

        async runPython(args) {
            try {
                const result = await window.pywebview.api.pycode(
                    String(args.PYCODE)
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
    }

    Scratch.extensions.register(new PythonExtension());
})(Scratch);
