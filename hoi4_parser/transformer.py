from lark import Transformer

class ParadoxTransformer(Transformer):
    def WORD(self, token):
        return str(token)

    def SIGNED_NUMBER(self, token):
        if "." in token:
            return float(token)
        else:
            return int(token)

    def ESCAPED_STRING(self, token):
        return token[1:-1]
